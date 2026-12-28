# Block pictures by subject

Pick one real case and show it at each step. The last column is the part people forget.

| Subject | The travelling example | Pictures for the blocks | Rule to draw on the data | Other choice or failure |
|---|---|---|---|---|
| Software | one request | the raw request, the parsed fields, the rows touched, a time bar per step | the timeout or limit line | the request that hits the worst case |
| AI model | one input | the input itself, token boxes, an attention or feature map, the scores | the decision threshold through all test cases | the input it gets wrong, a simpler baseline |
| Security | one file or packet | its bytes with the changed region marked, the parsed tree, the call it makes | the detection cutoff through safe and unsafe cases | the case it misses, false alarms with the count |
| Signals and radar | one echo or sound | waveform, spectrum, range map, detected peaks | noise floor and detection limit | the wall or noise level where it fails |
| Electronics | one pulse | measured voltage at each node, on one time axis | the logic threshold or safe area | the load that breaks it |
| Biology and medicine | one sample | the micrograph, the segmented cells, counts, dose curve | the cutoff with its uncertainty | the outlier, the control |
| Physics | one run | the apparatus to scale, the raw trace, the fit, the residuals | the law through the points | where the approximation ends |
| Business | one order | the invoice, days waiting at each desk, cash balance | the break-even or credit limit | the late order |
| History and law | one document or person | the passage itself, a map with the route, dated events on a true time scale | the date or clause that changed the outcome | the account that disagrees |
| Teaching | one worked problem | the same object after each step, changed part in red | the condition that makes the step legal | the common wrong step |

Two tests for a block picture:

1. It would look different if the input were different.
2. A reader could point at the part that this step changed.
