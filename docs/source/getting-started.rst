Getting Started
===============


The core of TrueML is its four-step explicit pipeline:

``forward`` → ``loss`` → ``gradient`` → ``backward``

Unlike high-level machine learning libraries that hide the training
process behind a single ``fit()`` method, TrueML exposes each step
so you can understand, inspect, and control the underlying mathematics.

Your First Model
----------------

Let's build a simple linear regression model using TrueML.

Import Dependencies
~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   import numpy as np

   from trueml.linear_model import LinearModel
   from trueml.losses import MSELoss

Prepare Data
~~~~~~~~~~~~

Generate a synthetic dataset with three input features and one target.

.. code-block:: python

   X = np.random.randn(100, 3)

   y = np.array(
       X @ np.array([1.5, -2.0, 0.5]) + 0.1
   ).reshape(-1, 1)

   n_features = X.shape[1]
   n_targets = y.shape[1]

Initialize Model and Loss
~~~~~~~~~~~~~~~~~~~~~~~~~

Initialize a linear model and mean squared error loss function.

.. code-block:: python

   model = LinearModel(n_features, n_targets, lr=0.01)
   loss_fn = MSELoss()

The Explicit Training Loop
~~~~~~~~~~~~~~~~~~~~~~~~~~

Train the model by explicitly executing each step of the pipeline.

.. code-block:: python

   for epoch in range(500):

       # Step 1: Forward Pass
       y_pred = model.forward(X)

       # Step 2: Loss Computation
       loss = loss_fn(y, y_pred)

       # Step 3: Gradient Computation
       dl_dy_pred = loss_fn.grad(y, y_pred)

       # Step 4: Backward Update
       model.backward(dl_dy_pred)

       if epoch % 100 == 0:
           print(f"Epoch {epoch} | Loss: {loss:.4f}")

Understanding the Pipeline
--------------------------

Each step represents an explicit part of the machine learning
training process.

1. Forward Pass
~~~~~~~~~~~~~~~

The model computes predictions using the input data, weights, and bias.

For linear regression:

.. math::

   \hat{y} = XW + b

.. code-block:: python

   y_pred = model.forward(X)

2. Loss Computation
~~~~~~~~~~~~~~~~~~~

The loss function measures the difference between predictions
and actual target values.

TrueML uses Mean Squared Error (MSE):

.. math::

   L = \frac{1}{n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2

.. code-block:: python

   loss = loss_fn(y, y_pred)

3. Gradient Computation
~~~~~~~~~~~~~~~~~~~~~~~

Calculate the derivative of the loss with respect to the predictions.

.. math::

   \frac{\partial L}{\partial \hat{y}}

.. code-block:: python

   dl_dy_pred = loss_fn.grad(y, y_pred)

4. Backward Update
~~~~~~~~~~~~~~~~~~

Pass the loss gradient into the model to compute parameter gradients
and update the weights and bias using gradient descent.

.. code-block:: python

   model.backward(dl_dy_pred)

Key Features
------------

Transparent Calculus
~~~~~~~~~~~~~~~~~~~~

The multivariable chain rule is exposed directly in code.
The loss function computes the derivative with respect to predictions,
and the model propagates that gradient through its Jacobian.

Strictly Stateless
~~~~~~~~~~~~~~~~~~

Models maintain their parameters, such as ``weights`` and ``bias``,
but do not cache training data such as ``X_train_`` or ``y_train_``.

You explicitly supply the input data whenever performing a forward
pass or computing gradients.

Auditable Mathematics
~~~~~~~~~~~~~~~~~~~~~

Every intermediate result is accessible as a standard NumPy array:

- ``y_pred`` — Model predictions.
- ``loss`` — Computed loss value.
- ``dl_dy_pred`` — Gradient of the loss with respect to predictions.
- ``dw`` — Gradient with respect to model weights.

You can inspect, print, modify, clip, or visualize these values
at any point in the training process.
