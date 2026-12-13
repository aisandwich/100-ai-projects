# Interview 3: IT Lead

*Video call. 25 minutes. Fictional.*

**FDE:** Can you walk me through where the maintenance data lives?

**IT Lead:** Four places. The equipment register, the sensor system, the technicians' notes and the failure log. I've exported all four to CSV for you.

**FDE:** Do they share an ID for each machine?

**IT Lead:** The register, sensors and failure log use the tag, like `P-14` or `C-07`. The notes don't. Technicians write on paper at the site, and a night clerk types them in. So you'll see `P-14`, `PUMP 14`, `p-14`, `P14`, `Pump-14`. Same pump.

**FDE:** Anything else I should know about the notes?

**IT Lead:** They're short and full of shorthand. "brg" is bearing, "vib" is vibration, "temp hi" is temperature high. Nobody has ever analysed them. They're just kept for audits.

**FDE:** And the sensors?

**IT Lead:** One reading per machine per day, the daily average. A few percent of days are missing: the gateway drops out. When a machine is down for repair, there are no readings at all.

**FDE:** How far back does it go?

**IT Lead:** What I sent you covers May to October 2026. Twenty-six weeks.

**FDE:** If we build something, where would it run?

**IT Lead:** Keep it simple. A script we can run every Monday at 5 am that reads the latest exports and sends a message. No new servers, please.
