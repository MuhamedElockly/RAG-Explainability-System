"""Training loop with early stopping and learning-rate reduction."""

import numpy as np
import tensorflow as tf


def train_model(model, train_ds, val_ds, y_train_labels,label_encoder,epochs_nums):
    if len(y_train_labels.shape) > 1 and y_train_labels.shape[1] > 1:
        y_integers = np.argmax(y_train_labels, axis=1)
    else:
        y_integers = y_train_labels

    early_stopping = tf.keras.callbacks.EarlyStopping(
        monitor="val_loss",
        patience=10,
        restore_best_weights=True,
        verbose=1
    )

    reduce_lr = tf.keras.callbacks.ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.2,
        patience=5,
        min_lr=0.00001,
        verbose=1
    )

    history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=epochs_nums,

        callbacks=[early_stopping, reduce_lr],
        verbose=1
    )

    return history
