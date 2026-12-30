Each one is something the results depend on. The unchecked ones come first.

| Assumption | Status | How we know |
|---|---|---|
| One cell of each type stands for all of them | Not checked | Each dataset comes from a single cell. Testing a second cell would check it. |
| Car sensors go wrong the way we simulate | Not checked | We haven't compared the errors we add with recordings from a car. |
| The HG2 cell didn't age during its tests | Not checked | We know the Panasonic one did. The dataset has repeated discharge tests that could check it. |
| One voltage curve suits the Panasonic cell at every temperature | Not checked | The dataset only measured that curve at 25 °C. |
| Every drive starts fully charged | Partly checked | The 14 drives that begin at rest read at least 4.17 V, which is close to full. The other 96 are already under load in the first second. |
| The recorded charge matches the current | Holds | Adding up the current ourselves agrees within 0.3 points on all 110 drives. Both use the same sensor, so this wouldn't catch a faulty one. |
| The Panasonic cell's capacity stays the same | Doesn't hold | It fell by 14%. See [[aging]]. |
