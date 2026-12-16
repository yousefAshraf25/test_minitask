# Maintenance category examples

| Category | Familiar app example | Requested change | Risk | Verification |
|---|---|---|---|---|
| Corrective | WhatsApp | Fix a bug where a sent message sometimes does not appear in the chat. | A fix could cause messages to be duplicated or still fail to send. | Send and receive messages in a test conversation. |
| Adaptive | WhatsApp | Update compatibility for a new phone operating-system release. | Notifications or media features might stop working on the new OS. | Run the app's key flows on a device using that OS. |
| Perfective | WhatsApp | Improve chat search so results appear faster. | Search might omit valid messages or return irrelevant results. | Search for known words in several conversations and compare results. |
| Preventive | WhatsApp | Refactor an old message-handling module to make future changes safer. | Refactoring might unintentionally change existing behavior. | Run regression tests for sending, receiving, and searching messages. |
