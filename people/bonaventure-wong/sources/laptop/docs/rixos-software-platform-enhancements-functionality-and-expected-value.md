---
type: source
source_type: laptop
title: Rixos Software Platform Enhancements_ Functionality and Expected Value
slug: rixos-software-platform-enhancements-functionality-and-expected-value
created: 2026-05-24
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.5
original_path: 'C:\Users\bonav\Downloads\Janus Slack Download\Rixos Software Platform Enhancements_ Functionality and Expected Value.docx'
original_size: 18818442
original_ext: .docx
category: docs
extracted_with: pandoc
extracted_at: '2026-06-08T20:50:31Z'
media_count: 16
media_dir: 'people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value'
language: en
---

# Rixos Software Platform Enhancements_ Functionality and Expected Value

_Extracted from `Downloads/Janus Slack Download/Rixos Software Platform Enhancements_ Functionality and Expected Value.docx` on 2026-06-08._

**Rixos Software Platform Enhancements: Functionality and Expected
Value**

This report details the planned functional enhancements to the smart
building software platform for the Rixos Premium Hotel, focusing on
optimizing operational control strategies, enhancing risk management,
and providing intuitive visualization. These features are designed to
build upon the foundational data collection and digital twin
capabilities established in Phase 1, driving significant value in energy
efficiency, operational excellence, and occupant experience.

**Report-Oriented Audience (e.g., higher-level management like the
General Manager, regional heads)**

**Characteristics:** This audience doesn't visit the site; they need
concise, direct, and quantifiable value.

**Focus:** Solve actual pain points and present quantifiable results.

**Key Value Points (in order of priority for reporting):**

**Energy Saving/Cost Reduction (节能):** Most critical, as it directly
relates to financial savings and is used to "ask for money."
Quantifiable (e.g., "how much was it before, how much is it now?").

**Environmental Improvement (环境提升):** Tied to energy saving, showing
an improved and less-affected environment.

**Reliability Enhancement/Preventative Maintenance
(可靠性提升/履职保障):** Show increased reliability and the ability to
prevent issues. This is about demonstrating "prevention" (e.g.,
detecting many "level one" anomalies but no "level two" actual
failures). The system's value is in identifying issues before they
become critical.

**Information Completeness/Data Accumulation
(资料的完备性/信息的积累):** The completeness of data, such as
connecting pipelines in old drawings. This is considered less of a
priority for a report.

**Reporting Style:** A short, two-page report. One page for a project
overview/software introduction, and the second page for results with
simple, quantifiable data.

**Experience-Oriented Audience (e.g., on-site visitors, those who want
to "feel" the value)**

**Characteristics:** This audience wants a direct, tangible experience.
They need to see, touch, and feel the platform's impact.

**Focus:** Create an immersive and impressive experience that showcases
the platform's capabilities in real-time.

**Three Core "Experience Points" (as defined by your boss, serving as
guiding principles for demonstration):**

**"Organization at Work" (组织在干活):** A fully digitized engineering
department driven by online data and workflows. This means eliminating
paper-based, offline processes. Show how sensors are working, people are
using work orders digitally, and data is constantly refreshing and
driving operations. This is about seeing a "live" department being
driven by data.

**"Software in Thought" (软件在思考):** Showcase the platform's
intelligence and AI capabilities. This involves:

**Autonomous Monitoring/Risk Control:** Demonstrating how the system
"thinks" and identifies potential issues (e.g., abnormal events view
showing "thinking process," "what I saw," "my推测," "my solutions").
This includes AI generating work orders and adapting its assessment
based on human feedback (e.g., if a human checks and finds no issue, the
AI re-evaluates).

**Operational Simulation/Optimization:** Showcasing how the AI simulates
different strategies (e.g., running at 50Hz vs. 45Hz) to achieve optimal
energy consumption or environmental control, with the AI's "thinking
process" printed out.

**Problem Discovery & Reporting:** This involves a multi-stage AI
process:

**Agent 1 (Point Problem Finder):** Identifies specific, isolated issues
from IoT data (e.g., "supply/return water temperature difference too low
at specific time").

**Agent 2 (Topic Generator):** Groups related "point problems" into
broader "topics" or recurring issues (e.g., "this type of problem
frequently occurs over a month"). This uses large language models (LLMs)
for complex correlations and inference.

**Agent 3 (Problem Analysis & Investigation):** If a topic is
identified, the system attempts to analyze causes and solutions. If it
can't, it generates an "investigation order" for humans to provide more
data.

**Agent 4 (Reporting Agent):** Generates reports for "resolved" topics
directly.

*(Future)* **Agent 5 (Decision Execution Agent):** Directly modifies
software configurations and issues work orders based on report
conclusions (not available yet).

**Key Concern for AI:** The potential cost of public cloud LLM tokens if
all sensor and work order data is processed by large models. Consider
using white-box models for initial problem detection to reduce costs.

**"Real World and Digital World in Synchronous Change"
(真实世界和物理世界数字世界在同步变化):** This is about **digital twin**
experience. It's not just about viewing 3D models on a screen, but about
connecting the physical and digital realities directly.

**Method:** Use tablets (iPads) or phones on-site. Scan QR codes on
physical assets to instantly bring up their digital twin information
(O&M info, maintenance records, strategies, IoT data, etc.).

**Interactive Demonstration:** Physically walk through the site,
pointing out equipment, then scanning codes to show their digital
counterparts and their history/status. This highlights the "information
management" aspect and the seamless flow between physical and digital.

**IDEAS for Phase 2**

1\. **Asset Inventory and Reconciliation**

A fundamental step in establishing a truly smart building is the
comprehensive inventory and reconciliation of all existing assets. This
process involves meticulous cross-verification of available
documentation (drawings, Building Automation System (BAS) data) with
on-site physical verification. Our goal is to build a highly accurate
and complete digital representation of the hotel's infrastructure, which
forms the bedrock for all subsequent smart functionalities.

We have already made significant progress in this area:

**Extensive Data Collection:** We have reconciled **2,716 equipment
objects** and **1,789 spatial objects** by cross-referencing existing
drawings, BAS data, and on-site observations. This ensures that our
digital models accurately reflect the physical reality of the hotel.

**Filling Information Gaps:** A critical part of this phase involves
identifying and rectifying missing information. We've discovered
numerous discrepancies where elements present on-site were absent from
drawings (e.g., un-drawn pipelines) or where technical parameters were
incomplete. Our team has diligently **completed missing asset technical
specifications**, established **equipment-to-space relationships**, and
mapped out **upstream and downstream dependencies** for various systems.

1.1 **Electrical Distribution System**

For the electrical system, we went beyond existing load schedules to
**supplement missing details on electrical load boards**, ensuring a
comprehensive understanding of power consumption at various points.

1.2 **HVAC Terminal Units**

For air conditioning terminal units, we performed detailed on-site
verification. This involved:

Confirming the **exact location and type** of each fan coil unit (FCU)
or other terminal device.

Verifying their **connection to the relevant supply and return air
ducts**.

Documenting the **specific zones or guest rooms they serve**.

Cross-referencing their operational status and sensor readings with the
BAS to **validate data accuracy and connectivity**.

Confirming the **presence and functionality of local controls** (e.g.,
thermostats) and their integration with the overall system.

1.3 **Domestic Water and Recycled Water Systems**

The initial drawings for these crucial systems were notably incomplete,
primarily displaying only partial equipment locations within machine
rooms and lacking full system diagrams detailing interconnections. This
significantly hampered effective modeling.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image1.png"
style="width:5.75in;height:3.59375in" />

To overcome this, we implemented a robust process:

We utilized the existing BAS platform's schematic for domestic water as
a reference for device connections, despite its limitations (e.g.,
unconnected pipes, unclear equipment functions, and the complete absence
of the recycled water system).

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image2.png"
style="width:5in;height:3.75in" />

Our team conducted **comprehensive panoramic photography** of the
machine rooms. These images serve as visual guides for the modeling
team, providing real-world context for equipment placement and pipe
routing.

Crucially, we performed **on-site, device-by-device hierarchical
analysis**, combining visual inspection with power distribution box
circuit names and direct assistance from the engineering department
staff. This meticulous process allowed us to accurately map the upstream
and downstream relationships for each piece of equipment.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image3.png"
style="width:5.75in;height:3.58333in" />

This detailed effort enabled us to successfully **model the entire
domestic water supply system** and conduct **two rounds of on-site
verification** against the generated model, ensuring high fidelity.

1.4 **Boiler Room**

We proactively identified and rectified inaccuracies within the existing
Building Automation System (BAS) itself.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image4.png"
style="width:5.75in;height:2.04167in" />

For instance, in the boiler room, the BAS schematic for the domestic hot
water system was found to have **incorrect pipe connections and fluid
flow directions** when compared to the actual physical setup. Since the
BAS interface did not allow for direct modification, our team undertook
the following:

We conducted **panoramic photography** of each machine room, allowing us
to virtually navigate and inspect the room's layout on our platform.

We then **corrected these discrepancies within our smart building
platform's digital representation**, ensuring that the real-world
configuration was accurately reflected. This corrected model will serve
as the reliable source of truth for all future optimizations and
maintenance activities.

This comprehensive asset inventory and reconciliation process ensures
that the digital twin of the Rixos Premium Hotel is not just a visual
representation, but an accurate, intelligent, and actionable model of
the building's entire infrastructure. This precision is vital for the
effective implementation of all subsequent smart functions.

2\. **Optimized Operational Control Strategies**

Our platform will implement advanced control strategies to reduce waste,
optimize system performance, and enhance the overall energy efficiency
of the hotel. These strategies leverage real-time data and intelligent
algorithms to make proactive adjustments.

2.1 **Guest Room HVAC and Balcony Door Interlock**

**Functionality:** A sensor will be installed on balcony doors in guest
rooms. When the balcony door is detected as open, the software platform
will immediately issue a command to shut down the corresponding fan coil
unit (FCU). Once the balcony door is detected as closed, the FCU will
automatically restart. This is a one-time command; if a guest manually
reactivates the FCU while the door is open, the system will allow it,
but the default behavior upon door opening will be to shut down the FCU.

**Expected Value:**

**Reduced Condensation Damage:** Significantly mitigates the risk of
condensation forming on internal surfaces, protecting valuable
furniture, fixtures, and interior finishes from moisture damage,
especially given the high ambient humidity (around 90%) and low
guest-set temperatures (18°C or lower). This is projected to **reduce
potential material loss and maintenance costs associated with water
damage**. Quantifying this value will involve tracking historical damage
reports and comparing them to post-implementation data.

**Decreased HVAC Load and Energy Consumption:** By preventing cold air
from escaping and warm, humid air from entering when balcony doors are
open, the system will **reduce the cooling load on the HVAC system**.
The calculation method for energy savings will involve monitoring FCU
runtime before and after implementation, correlated with temperature and
humidity data. The formula will consider the differential in cooling
required when the FCU is active versus when it is shut down during door
openings, and the associated cold energy consumption (in kWh or tons of
refrigeration) converted to AED based on the hotel's energy tariffs.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image5.png"
style="width:5.75in;height:4.83333in" />

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image6.png"
style="width:5.75in;height:3.9375in" />

2.2 **Fresh Air Handling Unit (AHU/FAHU) Optimization**

**Functionality:** Our platform will implement an AI-driven control
strategy for Fresh Air Handling Units (AHU) and Fan Coil Units (FAHU),
as defined by Mr. Shen's algorithms. This strategy aims to optimize the
supply air temperature and humidity setpoints based on real-time indoor
conditions and predicted needs, reducing the significant cold and reheat
energy consumption typical in high-humidity environments. We will
install **cold energy meters and electricity meters** on these units to
precisely measure consumption before and after optimization. The user
interface will feature an intuitive "AI-driven" representation of this
autonomous control.

**Key Optimization Principles:**

**Reduced Dehumidification Energy:** By optimizing the cooling and
reheating process, the system will minimize the "cold-heat offset" where
air is overly cooled for dehumidification and then reheated.

**Predictive Control:** Leveraging real-time data from **temperature,
and humidity sensors** within relevant zones, the AI will adjust fresh
air and exhaust air rates to meet actual occupancy demands, rather than
operating at fixed, potentially excessive, capacities.

**Reheating Logic Control:** The AI will precisely control reheating
logic to ensure comfort without over-consuming energy for re-heating.

**Variable Frequency Drives (VFD) Implementation:** For units currently
lacking VFDs, the strategy will include recommendations or controls to
leverage VFDs for fan electricity savings.

**Expected Value:**

**Significant Energy Cost Reduction:** Given the high cost of cooling in
the UAE, the optimization of AHU/FAHU operations presents substantial
energy savings.

**Cold Energy Savings:** An estimated **5% of total cold consumption
(valued at approximately 263,000 AED annually)**, as AHUs/FAHUs account
for over 30% of the total cold consumption. Cold energy meters will
directly validate these savings.

**Fan Electricity Savings:** An estimated **15% reduction in fan
electricity consumption (valued at approximately 135,000 AED
annually)**, particularly by integrating VFD control for the \>90% of
units currently without them. Electricity meters will directly validate
these savings.

**Enhanced System Transparency:** Real-time metering and dashboard
insights will provide unprecedented transparency into AHU/FAHU
performance and energy consumption, allowing for data-driven
decision-making.

**Improved Occupant Comfort:** By intelligently managing indoor
environmental conditions, the system will maintain optimal temperature
and humidity levels, enhancing guest comfort.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image7.png"
style="width:5.75in;height:2.82292in" />

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image8.jpeg"
style="width:5.75in;height:3.22917in" />

2.3 **Pool Heat Pump Optimization (need to analyze data)**

**Functionality:** The software platform will integrate with the
existing Building Automation (BA) system to monitor the supply and
return water temperatures of pool heat pumps. Electrical meters will be
installed to monitor the heat pump's power consumption. The platform
will analyze this data to identify instances of inefficient operation,
such as simultaneous heating and cooling, or excessive energy
consumption. Using pre-defined algorithms and potentially
forward-looking controls (especially crucial during periods of
significant day-night temperature swings), the system will aim to
regulate heat pump operation to maintain the target 28°C pool
temperature with minimal energy waste.

**Expected Value:**

**Reduced Energy Consumption from Heat Pumps:** By optimizing heat pump
operation and avoiding conflicting heating/cooling cycles, the system
will **reduce electricity consumption**, contributing to overall energy
savings for the hotel. Direct measurement via newly installed
electricity meters will quantify this.

**Consistent Pool Temperature:** Ensures the hotel maintains the desired
28°C pool temperature for guest satisfaction while minimizing the energy
required to do so.

2.4 **ETS Chilled Water Pump Optimization (need to analyze data)**

**Functionality:** The platform will gather **electricity consumption
and flow rate data** for all Chilled Water (CHW) pumps in the Energy
Transfer Station (ETS). This data will enable a detailed analysis of
pump performance, calculating factors such as pump head and efficiency.
The aim is to identify inefficiencies arising from the current mixed
operation of variable frequency drive (VFD) and fixed-speed parallel
pumps, which can lead to increased energy consumption due to "pump
throttling." Based on this analysis, the system will recommend or
automatically implement optimized pump sequencing and VFD control
strategies.

**Expected Value:**

**Optimized Pump Efficiency:** Rectifies the inefficiencies caused by
mismatched pump operation, leading to **reduced electricity consumption
for chilled water circulation**.

**Extended Equipment Lifespan:** Operating pumps within their optimal
efficiency zones can reduce wear and tear, potentially extending
equipment lifespan and reducing maintenance costs.

**Data-Driven System Design:** Provides crucial data for future design
improvements or adjustments to the CHW pumping system.

2.5 **Kitchen Exhaust Fan Variable Frequency Control (or On/Off
Adjustment) (need to analyze data)**

**Functionality:** Currently, kitchen exhaust fans operate without
intelligent control. The platform will introduce **variable frequency
drive (VFD) control or intelligent on/off scheduling** for these fans
based on real-time kitchen usage patterns. This could involve
integrating with kitchen equipment usage sensors (if feasible) or simply
implementing time-based schedules that adapt to typical peak and
off-peak kitchen activity.

**Expected Value:**

**Reduced Electricity Consumption:** By varying fan speed according to
actual demand, or by shutting down fans during periods of low activity,
the system will significantly **reduce electricity consumption** from
kitchen exhaust fans.

**Improved Air Quality Management:** Ensures adequate ventilation when
needed while preventing over-ventilation and associated energy waste
during quieter periods.

**Enhanced Efficiency:** The ability to dynamically adjust fan operation
will lead to a more efficient and responsive ventilation system.

We need to figure out the current operation strategy for exhaust fans.

3\. **Risk Management (for systems and equipments)**

Our software platform will transform the hotel's approach to risk
management from reactive to proactive, leveraging data and intelligent
alerts to minimize downtime and enhance operational stability.

3.1 **Risk Incident Management & RCC Risk Event List**

**Functionality:** The system will implement a comprehensive **Risk
Event List (RCC - Real-time Condition Control)**. Instead of passively
waiting for failures, the platform will enable **proactive risk
management** by:

**Defining Targets and Cycles:** Establishing clear targets for key
performance indicators (KPIs) and defining monitoring cycles.

**Post-Mortem Analysis:** Facilitating systematic review and learning
from past incidents.

**Early Anomaly Detection:** Leveraging IoT integration (e.g., from
electric meters and indoor environment sensors) to detect subtle
anomalies that may precede critical failures.

**Configurable Alarm Rules:** Allowing for the setup of custom alarm
rules and thresholds based on operational parameters.

**Expected Value:**

**Shift from Reactive to Proactive:** Transitions operations from
addressing failures after they occur ("bad to say") to **identifying
warning signs and intervening before significant issues arise**. This
leads to improved reliability and reduced emergency repair costs.

**Lowered Operational Costs & Higher Efficiency (for proactive
approaches):** Even for previously proactive management, the system
offers the potential for **cost reduction or increased efficiency**
through data-driven insights and automated monitoring.

**Faster Detection (for previously reactive approaches):** For
previously reactive areas, the system ensures **quicker detection of
issues**, even if the response remains somewhat reactive initially.

**Reduced Fault Duration:** By rapidly identifying the root cause of
issues and pushing immediate, actionable information, the system will
**significantly decrease the time taken to identify and resolve
faults**. This minimizes operational disruptions and guest
inconvenience.

|  |  |  |  |  |
|:---|:---|:---|:---|:---|
| Specialty | Type | Equipment | Translation | Quantity |
| Electricity | Low Voltage and Distribution | Transformer | 变压器 | 6 |
|  |  | Low Voltage Capacitor Compensation Cubicle | 低压电容器补偿柜 | 6 |
|  |  | Low Voltage Incoming Feeder Cubicle | 低压进线柜 | 8 |
|  |  | Low Voltage Withdrawable Switchgear | 低压抽出式开关柜 | 59 |
|  |  | Low Voltage Tie Cubicle | 低压联络柜 | 3 |
|  |  | Low Voltage Feeder Cubicle | 低压馈线柜 | 35 |
|  |  | Low Voltage Dual Power Transfer Switch Cubicle | 低压双电源自动转换开关柜 | 6 |
|  |  | Low Voltage Distribution Cubicle | 低压配电柜 | 114 |
|  |  | Low Voltage Final Distribution Cubicle | 低压终端配电柜 | 395 |
|  | Generator | Diesel Generator | 柴油发电机 | 3 |
|  |  | Generator Circuit Breaker Cubicle | 发电机断路器隔间 | 3 |
|  | UPS | Battery Pack | 电池组 | 2 |
|  | Curcuit | All kinds of circuits | 回路 | 837 |
| HVAC | ETS | Chilled water pump | 冷冻泵 | 4 |
|  |  | Heat Exchanger | 板换 | 3 |
|  | Terminals | AHU | 空调箱 | 8 |
|  |  | FAHU | 新风机 | 14 |
|  |  | FCU | 风机盘管 | 975 |
|  | Ventilation | EAF | 排风机 | 37 |
| Fire | Fire Protection | EAF |  | 9 |
|  | Fire Make-up Air Fan | FAF | 消防补风机 | 2 |
|  | Mechanical Pressure Fan | SPF | 消防加压风机 | 8 |
| Water | Hot Water | Hot Water Storage Tank | 生活热水箱 | 11 |
|  |  | Solar Collector | 太阳能热水板 | 51 |
|  | Domestic Water | Raw Water Tank | 原水箱 | 2 |
|  |  | Filter Water Tank | 过滤水箱 | 2 |
|  |  | Domestic Water Pump | 自来水泵 |  |
|  |  | ?? | 过滤 |  |
|  |  | ionization | 离子化 | 1 |
|  | Graywater Recycle System | ？？ |  |  |
|  | Swimming Pool | Pool Pump | 泳池水泵 |  |
|  |  | Heat Cool Pump | 泳池热泵 |  |

3.2 **Accelerated Fault Resolution: Worker Skill Enhancement & System
Information Support**

**Functionality:** The platform will integrate with the Building
Automation (BA) system to receive and analyze alarms. Based on this
analysis, the system will **automatically push actionable insights and
suggested remedies directly to maintenance personnel via mobile
devices**. This will include:

**Alarm List with Context:** A clear list of active alarms with detailed
context.

**Troubleshooting Suggestions:** Pre-defined or AI-generated
recommendations for diagnosing and resolving the issue.

**Expected Value:**

**Faster and More Accurate Problem Resolution:** By providing immediate,
targeted information, the system empowers maintenance staff to diagnose
and address issues more quickly and accurately, **reducing downtime and
improving mean time to repair (MTTR)**.

**Enhanced Worker Productivity:** Reduces time spent on manual diagnosis
and information gathering, allowing technicians to focus on resolution.

**Improved Skill Transfer:** System-provided guidance can help upskill
less experienced technicians.

3.3 **Optimized Maintenance Routines & Record Keeping**

**Functionality:** The platform will allow for **digitalization and
optimization of current patrol and maintenance routes and frequencies**.
It will identify areas where manual inspections can be replaced or
augmented by continuous IoT monitoring. The system will facilitate
digital record-keeping for all maintenance activities, including
observations, repairs, and component changes.

**Expected Value:**

**Reduced Equipment Damage:** By ensuring timely and effective
preventive maintenance, the system aims to **lower the incidence of
equipment breakdown and associated damage**.

**Increased Efficiency in Patrols:** Streamlines and potentially
automates routine checks, optimizing resource allocation.

**Comprehensive Maintenance Records:** Provides a detailed, searchable
history of all maintenance activities, crucial for asset management,
warranty claims, and long-term planning.

3.4 **Performance Dashboard**

**Functionality:** A dedicated "Outcomes Dashboard" will be developed,
featuring multiple benchmarks to provide a clear comparison of the
hotel's performance against industry standards and historical data. Key
metrics displayed will include:

**Anomaly Count:** Number of detected operational anomalies.

**Fault Count:** Number of system-reported faults.

**Response Time:** Time elapsed from fault occurrence to technician
response.

**Duration of Fault:** Time taken to resolve a fault.

**Expected Value:**

**Clear Performance Visibility:** Provides immediate, high-level
insights into the effectiveness of smart building operations and risk
management.

**Benchmarking & Continuous Improvement:** Enables the hotel to compare
its performance against internal goals and external benchmarks, driving
continuous operational improvements.

**Accountability & Decision Support:** Offers data to support
operational decisions and demonstrate the tangible impact of the smart
building investment.

4\. **Intuitive User Experience & Visualization**

Beyond raw data and control, the software platform will offer highly
intuitive and visually engaging interfaces, critical for both
operational staff and showcasing the project's success.

4.1 **Hotel Energy Flow Map**

**Functionality:** A comprehensive and interactive **energy flow map of
the entire hotel** will be developed. This visualization will
graphically represent how energy (electricity, cold energy, hot water)
is consumed across different areas and systems within the hotel. It will
illustrate energy sources, distribution networks, and end-use points.
The map will also highlight opportunities for **energy substitution**,
such as exploring the economic feasibility of using waste heat for
domestic hot water or dehumidification processes.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image9.png"
style="width:5.75in;height:2.92708in" />

**Expected Value:**

**Clear Energy Consumption Overview:** Provides an **immediate,
intuitive understanding of the hotel's energy consumption patterns and
cost distribution**, which is crucial for non-technical stakeholders and
potential future clients.

**Strategic Energy Management:** Helps identify major energy consumers,
areas of waste, and potential synergies for energy recovery or
substitution, supporting future energy reduction and decarbonization
efforts.

**Showcase for International Visitors:** As a pilot project, this visual
tool will be a powerful demonstration of the hotel's commitment to
energy management and sustainability to potential clients and partners.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image10.jpeg"
style="width:5.75in;height:2.875in" />

Below is the energy breakdown model for Rixos Saadiat:

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image11.png"
style="width:5.75in;height:7.8125in" />

4.2 **Risk Heatmap**

**Functionality:** A dynamic "Risk Heatmap" will be displayed on the
dashboard, visually representing the real-time operational health of
various building systems and zones. Areas with no detected issues will
appear "green." Users will be able to click on any section of the map to
drill down and understand the specific reasons for its status (e.g.,
"why is this area green?" showing normal temperature ranges, no active
alarms, etc.).

**Expected Value:**

**Instant Operational Health Overview:** Provides a quick, at-a-glance
understanding of the hotel's operational status, allowing management to
prioritize attention.

**Proactive Issue Identification:** Visually highlights potential areas
of concern, enabling preemptive action before issues escalate.

**Enhanced Transparency:** Builds confidence by showing the continuous
monitoring and stable operation of critical systems.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image12.png"
style="width:5.75in;height:2.92708in" />

4.3 **System Diagram Visualization**

**Functionality:** Detailed digital representations (system diagrams) of
key hotel infrastructure will be available on the platform, allowing for
easy navigation and understanding of complex systems. These will
include:

ETS (Energy Transfer Station) and Chilled Water Plant Room

AHU / FAHU systems

Guest room HVAC terminals (with environmental parameters like
temperature and humidity)

Domestic Hot Water System

Domestic Water Supply System

Electrical Distribution System

**Expected Value:**

**Improved Operational Understanding:** Provides a clear visual context
for maintenance and operational staff, aiding in troubleshooting and
training.

**Enhanced System Monitoring:** Allows users to intuitively track
real-time data points within the context of the overall system layout.

**Streamlined Communication:** Facilitates clearer discussions about
system performance and potential issues between various teams.

4.4 **Renewable Energy Application Dashboard**

**Functionality:** A dedicated dashboard will visualize the hotel's
renewable energy contributions, focusing on:

**Solar Panel Supply:** Displays real-time and historical **electricity
generation from the solar panels**, specifically demonstrating their
contribution to powering the wave pool pumps during daytime operations.
A new electric meter will be installed for precise measurement.

**Solar Hot Water Contribution:** Monitors the **proportion of domestic
hot water supplied by solar thermal systems** versus traditional
boilers. This will allow for assessment of the solar system's efficiency
and potential for further integration, considering seasonal variations
in demand and solar irradiance.

**Expected Value:**

**Showcase of Sustainability Efforts:** Clearly demonstrates the hotel's
commitment to renewable energy and environmental responsibility, a
significant value proposition for guests and corporate clients.

**Quantifiable Renewable Energy Impact:** Provides concrete data on the
actual energy supplied by renewable sources, enabling accurate reporting
and future planning.

**Optimization of Renewable Integration:** Identifies opportunities to
further increase the reliance on renewable energy (e.g., by augmenting
solar hot water capacity if boiler contribution remains high), aligning
with broader sustainability goals. This will account for the significant
seasonal and diurnal temperature variations in the UAE to ensure a
stable hot water supply.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image13.jpeg"
style="width:5.75in;height:3.22917in" />

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image14.jpeg"
style="width:5.75in;height:3.22917in" />

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image15.jpeg"
style="width:5.75in;height:3.22917in" />

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\rixos-software-platform-enhancements-functionality-and-expected-value/media/image16.jpeg"
style="width:5.75in;height:3.0625in" />

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><a
href="https://ev98q014yo.feishu.cn/docx/XSFWdsMz8oB0tYxLmjochystn1c">Rixos
Saadiat Outcome 价值产出规划（内部）</a></p>
<p>中文草稿版</p></td>
</tr>
</tbody>
</table>

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><a
href="https://ev98q014yo.feishu.cn/docx/HFYEdyHuXokISyxwYMtcIpvhnXc">MEOS
Implementation Proposal for Rixos Premium Saadiyat Island</a></p>
<p>原来的初步方案</p></td>
</tr>
</tbody>
</table>
