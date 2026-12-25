"""TCN-BiLSTM-Attention network definition."""

import tensorflow as tf
from tensorflow.keras.layers import (
    LSTM,
    Activation,
    Add,
    BatchNormalization,
    Bidirectional,
    Concatenate,
    Conv1D,
    Dense,
    Dropout,
    Input,
    Lambda,
    Multiply,
    Softmax,
)
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam


def build_model(window_size, n_features, n_classes):

    inputs = Input(shape=(window_size, n_features), name="main_input")

    # ================= [  TCN ] =================
    x_tcn = Conv1D(64, kernel_size=3, padding='same', dilation_rate=1)(inputs)
    x_tcn = BatchNormalization()(x_tcn)
    x_tcn = Activation('relu')(x_tcn)
    x_tcn = Dropout(0.2)(x_tcn)
    x_tcn = Conv1D(64, kernel_size=3, padding='same', dilation_rate=1)(x_tcn)
    x_tcn = BatchNormalization()(x_tcn)

    shortcut_1 = Conv1D(64, 1, padding='same')(inputs)
    tcn_1_out = Add()([x_tcn, shortcut_1])
    tcn_branch_1 = Activation('relu')(tcn_1_out)

    x_tcn = Conv1D(128, kernel_size=3, padding='same', dilation_rate=2)(tcn_branch_1)
    x_tcn = BatchNormalization()(x_tcn)
    x_tcn = Activation('relu')(x_tcn)
    x_tcn = Dropout(0.2)(x_tcn)
    x_tcn = Conv1D(128, kernel_size=3, padding='same', dilation_rate=2)(x_tcn)
    x_tcn = BatchNormalization()(x_tcn)

    shortcut_2 = Conv1D(128, 1, padding='same')(tcn_branch_1)
    tcn_branch_final = Add()([x_tcn, shortcut_2])
    tcn_branch_final = Activation('relu')(tcn_branch_final)

    # ================= [ Bi-LSTM ] =================
    lstm_branch = Bidirectional(LSTM(64, return_sequences=True))(inputs)
    lstm_branch = BatchNormalization()(lstm_branch)

    # ================= [Attention ] =================
    merged = Concatenate()([tcn_branch_final, lstm_branch])

    refined = Conv1D(128, kernel_size=1, padding='same', activation='relu')(merged)

    attention_weights = Conv1D(1, kernel_size=1, padding='same')(refined)
    attention_weights = Softmax(axis=1, name='attention_weights')(attention_weights)

    attention_out = Multiply()([refined, attention_weights])
    attention_flat = Lambda(lambda x: tf.reduce_sum(x, axis=1))(attention_out)

    x = Dense(256, activation='relu')(attention_flat)
    x = BatchNormalization()(x)
    x = Dropout(0.4)(x)

    outputs = Dense(n_classes, activation='softmax', name="main_output")(x)

    model = Model(inputs=inputs, outputs=outputs)

    model.compile(
        optimizer=Adam(learning_rate=0.001),
        loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=False),
        metrics=['accuracy']
    )

    return model
