---
title: "Email & Messaging"
author: "n0hup // RELAY"
date: "2026-12-09"
version: "1.1.1"
document-id: "RSC-002"
status: "Stable release v1.1.0"
---

# Composition
New HTML messages SHOULD use Arial 11 pt, #202124. Replies and forwards SHOULD use Arial 11 pt, #34495E. The brand line uses Courier New 10 pt, #526B57.

Every RELAY email signature MUST begin after a blank line with two ASCII hyphens and exactly one space, then a newline. The next line is Best regards,. Preserve the trailing space in plain text.

```text
Confirmed. Please proceed.

-- 
Best regards,
[Operator name]
n0hup // RELAY
n0hup.nl
Connection lost. Mission continues.
```

Replies MAY use the compact signature with the operator name and n0hup // RELAY. Use meaningful subjects and retain From, Date, To and Subject in formal correspondence. In technical discussions, quote just the relevant passage using >; deeper levels use >> and >>>. Keep complete records independently.

| Outlook for Mac setting | Recommended |
|---|---|
| CC visible | ON |
| BCC visible | OFF |
| Automatically add yourself | Do not add |
| Separate composing window | ON |
| Undo Send | 10 seconds if supported |
| Indent original | OFF |
| Use original message format | OFF when suitable |
| Only reply to selected text | OFF |
| Close original after sending | ON |
| Attribution | From, Date, To, Subject |
| Mail merge account | Verify intended account; Eurodesign only for Eurodesign work |

Plain text SHOULD target 72 characters; Format=Flowed generation SHOULD remain within 78 characters including quote markers and whitespace. Do not manually wrap HTML prose. Preserve fixed layout for code and ASCII diagrams. Test light and dark email rendering.

Mailboxes: relay@n0hup.nl (general); engage@n0hup.nl (clients/contracts); talent@n0hup.nl (recruitment).

Automated subjects follow [RELAY][CATEGORY] Description, with INCIDENT, MAINTENANCE, RELEASE, SECURITY, RECOVERY or REPORT. Preserve Message-ID, In-Reply-To and References through the mail library.

References: [RFC 3676](https://www.rfc-editor.org/rfc/rfc3676.html), [RFC 5322](https://www.rfc-editor.org/rfc/rfc5322.html). The signature separator is a recognized plain-text convention; blank line and sign-off placement are RELAY-specific.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-05 | Initial baseline |
| 1.1 | 2026-12-05 | Consolidated release candidate |

## RFC and RSC hyperlinks / 1.1.1

2026-12-09. RFC and RSC hyperlinks.
