# Narration — What Is an API and How Does a Model Become a Service

## B00 — OPEN
A trained model sitting in a notebook cannot automatically help another application. An API gives software a defined way to send the model input and receive a structured result.

## B01 — THE CONTRACT
API stands for application programming interface. Think of it as a contract: the client sends information in an agreed format, the service performs its work, and the response follows another agreed format.

## B02 — AN ENDPOINT
An endpoint is one specific address in that interface. A health endpoint can report whether the service is available. A scoring endpoint can accept features, run the model, and return a prediction.

## B03 — VALIDATE THE REQUEST
Before calling the model, the service should validate the request. Counts should not be negative, required values should be present, and fields should use the expected data types. Invalid input should fail clearly.

## B04 — BUILD THE FEATURES
The service then converts the request into the exact feature structure used during training. This can include derived values such as followers divided by following and posts divided by followers.

## B05 — CALL THE MODEL
Once the feature row is ready, the service calls the saved model. For a probabilistic classifier, the result can be a risk score rather than only a hard yes-or-no label.

## B06 — RETURN USEFUL CONTEXT
A responsible response includes more than the score. It can return the review priority, supporting evidence, model version, and a disclaimer describing what the prediction does and does not mean.

## B07 — HEALTH IS NOT QUALITY
A successful health check only shows that the software and model loaded. It does not prove that the model is accurate, fair, secure, current, or appropriate for a new population.

## B08 — PRODUCTION REQUIREMENTS
Before production, an API also needs authentication, rate limits, logging, monitoring, privacy controls, error handling, tests, versioning, and a plan for model updates and rollback.

## B09 — CLOSE
An API turns a model into a reusable software component, but deployment adds responsibilities beyond prediction. The interface must validate, explain, protect, and monitor. I’m Karishma, with Humanitarians AI.
