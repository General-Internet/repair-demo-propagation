# repair-demo-propagation

Synthetic fixture for the Auditor repair pipeline (producer→typed-consumer
propagation). `test_propagation.py` fails on the current code because
`consumer.py` selects a strict subset of the producer's fields; the fix
propagates the full field set. Used to exercise the shared Solver end to end.

# PR HEAD MARKER: proposed change only on this branch
