---
type: source
source_type: laptop
title: MEOS Implementation Proposal for Rixos Premium Saadiyat Island
slug: meos-implementation-proposal-for-rixos-premium-saadiyat-island
created: 2026-05-24
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.5
original_path: 'C:\Users\bonav\Downloads\Janus Slack Download\MEOS Implementation Proposal for Rixos Premium Saadiyat Island .docx'
original_size: 6782168
original_ext: .docx
category: docs
extracted_with: pandoc
extracted_at: '2026-06-08T20:49:22Z'
media_count: 20
media_dir: 'people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island'
language: en
---

# MEOS Implementation Proposal for Rixos Premium Saadiyat Island

_Extracted from `Downloads/Janus Slack Download/MEOS Implementation Proposal for Rixos Premium Saadiyat Island .docx` on 2026-06-08._

**MEOS Implementation Proposal for Rixos Premium Saadiyat Island**

1\. **Introduction**

1.1 **Background**

Rixos Premium Saadiyat Island

Rixos Premium Saadiyat Island is a unique resort, where exclusivity and
luxury define every experience and every time. Rixos Premium Saadiyat
Island is located in the Saadiyat Island district with 278 rooms and 12
villas.

1.2 **Objectives of This Proposal**

Centered on the definition of a smart building and its evolution toward
a smart hotel, we selected specific core subsystems from the major
intelligent categories as the focus of our investigation.

Main equipment systems which AI FM solutions focus on

Energy supply: Electricity(with Diesel Generator), natural gas, water
supply;

Space cooling: AHU, FAHU(some with heat recovery wheels/reheat)+FCU

Water supply: water treatment, reclaimed water, CDP

Domestic hot water: Solar heating, boiler, individual electricity
heating(for villas)

Pool: Circulating purification pumps/tanks, heat cool pump

Fountain: Circulating purification pumps/tanks, fountain pump

fire protection, elevators, CCTV, BMS, EMS, kitchen equipment(Exhaust &
purification/make up fans), Landry, Spa, EV(installation in progress),
etc

To gain a comprehensive understanding, we conducted 2 online interviews
and undertook 3 days of on-site technical assessments. By integrating
real-time and historical operational data, along with relevant
engineering documentation, system design schematics, and other
resources, this report aims to reconstruct the current state of the
pilot sites from a technical perspective. Through this analysis, we will
identify gaps relative to industry best practices and provide actionable
optimization recommendations tailored to enhance the sustainablity,
productivity, safety and user experience of these two pilot sites.

2\. **Key Areas for Improvement**

Brief introduction of recommended improvement areas based on the
evaluation results.

![](C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image1.png)

**点击图片可查看完整电子表格**

3\. **Implementation Plan**

3.1 **Two Phases of Implementation**

**Phase 1: Build Digital Twins and Data Collection for AI Modeling**

**Focus:**

Data Acquisition: Install indoor environment sensors (temperature,
humidity, CO2, etc.) and electricity meters throughout the hotel.

Data Collection: Deploy servers and establish secure data communication
channels to collect data from sensors and meters.

Digital Twin Development: Create a basic digital twin model of the
hotel, incorporating key building systems and initial sensor data.

On-Site Research: Conduct thorough on-site research to gather baseline
data on energy consumption, operational processes, and occupant
behavior.

Data Visualization: Develop dashboards to visualize collected data,
allowing stakeholders to easily understand current building performance.

**Key Deliverables:**

Fully operational data collection system.

Basic digital twin model with initial sensor data.

Keep collecting operating data without smart system for at least 3 month
as reference data.

MEOS Platform with assat management and data visualization dashboards.

**Milestones:**

Sensor and meter installation completion.

The data collection system is fully operational.

Initial digital twin model developed.

On-site research completed and documented.

Data visualization dashboards developed and presented to stakeholders.

**Phase 2: MEOS SYSTEM Deployment and Data Driven Operating**

**Focus:**

Software Integration: Install and configure software modules for:

Energy Management System (EMS) with AI-powered features.

O&M Management System with workflow management, SOP integration, and
predictive maintenance capabilities.

Asset Management System with spatial and relational search capabilities.

System Integration: Integrate all software modules with the data
collection system and the digital twin. Fix the control failure in the
BA system.

System Optimization:

Add frequency converters to AHUs and achieve automatic control.

Fine-tune AI algorithms for HVAC control and energy optimization.

Refine predictive maintenance models and energy consumption pridiction
models based on collected data.

Optimize workflows and SOPs based on operational insights.

Continuous Improvement:

Regularly analyze data, identify areas for improvement, and make
necessary adjustments.

Continuously update the digital twin model with new data and system
changes.

**Key Deliverables:**

Fully integrated and operational smart building platform with AI.

Improve the control system and do some retrofitting (e.g. Frequency
control). Optimized energy consumption and reduced operational costs.

Improved occupant comfort and indoor environmental quality.

Enhanced maintenance efficiency and reduced downtime.

A continuously evolving and improving smart building system.

Save the duration of management work, such as the time to produce
reports。

**Milestones:**

Successful installation and configuration of all software modules.

Completion of system integration and testing.

Demonstration of AI-powered energy optimization capabilities.

Implementation of optimized maintenance schedules.

Regular data analysis and performance reporting.

3.2 **Description of implementation content**

The implementation content mainly includes the following:

Digital delivery: (1) Space: Conduct forward modeling based on drawings
and on-site space distribution; (2) Equipment: In combination with
drawings and on-site equipment installation conditions, carry out
modeling and reverse delivery work for energy management (transformer
and distribution rooms, floor electrical shafts), environmental
monitoring (floor spaces, outdoor temperature and humidity), heat
exchange station control (air conditioning pump rooms), terminal control
(air conditioning machine rooms), water supply and drainage monitoring
(domestic pump rooms, central water pump rooms, solar energy, boilers),
swimming pools (circulation pumps, heat pumps), fountains (circulation
pumps, fountain pumps), elevators, ventilation equipment, etc.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image2.jpeg"
style="width:5.75in;height:1.46875in" />

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image3.jpeg"
style="width:5.75in;height:4.30208in" />

Engineering renovation: (1) Install and debug IAQ sensors, electricity
meters, cold/hot water meters and other equipment according to the
on-site detailed design points. Please refer to the detailed equipment
quantity list.

![](C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image4.png)

**点击图片可查看完整电子表格**

The engineering networking team should complete the networking work for
the engineering transformation part based on the system diagram.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image5.png"
style="width:5.75in;height:2.78125in" />

Engineering transformation of the frequency converter and control
cabinet in the second stage, as well as integration and repair of the
existing BA system.

The detailed implementation contents are as follows:

3.2.1 **Digital twins building (Phase 1)**

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image6.png"
style="width:5.75in;height:2.4375in" />

1.Deployment of Digital Twin Platform

The platform is mainly applied to digital delivery data. Delivery
engineers can use delivery tools to deliver data to it.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image7.jpeg"
style="width:5.75in;height:3.34375in" />

Delivery of Mechanical and Electrical Equipment

Modeling, verification and registration of equipment objects are carried
out in units of space. The operation steps include on-site verification
of drawings, model generation, model checking and equipment delivery to
complete the delivery of mechanical and electrical equipment.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image8.jpeg"
style="width:5.75in;height:3.8125in" />

Relationship and System Diagram Delivery

Relationships include affiliation relationships, service relationships,
control relationships, etc. The delivery of relationships and system
diagrams is accomplished through both manual delivery and automatic
calculation. e

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image9.jpeg"
style="width:5.75in;height:3.94792in" />

3.2.2 **IAQ sensor installation (Phase 1)**

IAQ sensors are mainly used to measure the temperature and humidity of a
space as well as the carbon dioxide content.The installation height is
approximately 1.8 meters. Within this height range, it can accurately
reflect the temperature conditions within the pedestrian area height.
Suitable installation locations include the sides of columns, the sides
of partition walls, and other vertical surfaces, but it should not be
installed close to the ceiling. Moreover, it can prevent accidental
damage by people.

The power supply mode is battery-powered, the communication mode is
LoRaWAN wireless communication, and the sensor does not require wiring
to work.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image10.jpeg"
style="width:1.47917in;height:1.35417in" />

Environment Sensor (1)

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image11.png"
style="width:3.375in;height:3.1875in" />

Environment Sensor (2)

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image12.png"
style="width:5.75in;height:3.59375in" />

Environment Sensor (3)

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image13.jpeg"
style="width:1.51042in;height:1.65625in" />

Gateway

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image14.jpeg"
style="width:5.75in;height:4.78125in" />

Key Parameters

3.2.3 **Electricity meter installation and integration (Phase 1)**

Electric metering is mainly used to measure the electricity consumption
data of equipment within buildings, facilitating the statistics of
electrical energy consumption of building equipment. Electric meters are
mainly installed in distribution rooms and strong current rooms, and
there are two installation methods: rail-mounted and embedded.

When installing an electricity meter, it is necessary to carry out
power-off operations at the installation site to prevent accidents such
as electric shock to personnel or power supply failures during
installation.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image15.png"
style="width:4.84375in;height:6.44792in" />

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image16.png"
style="width:5.75in;height:4.5625in" />

Electricity Meter

In addition to installing electricity meters for electricity
measurement, it is also necessary to connect the installed meters. For
the connection, communication with the original system manufacturer is
required to discuss the connection plan, and the manufacturer should
provide a list of the original system's points.

3.2.4 **Cold/Hot Water Meter (Phase 1)**

The cooling meter is mainly used for the measurement of cooling capacity
in heat exchange stations and AHUs, facilitating the statistics of
cooling energy consumption within buildings.

The heat meter is mainly used for the measurement of heat from solar
energy and boilers, facilitating the statistics of heating energy
consumption within buildings.

The metering equipment is installed in a pipe section scheme, which
requires pipe cutting and welding at the installation site. Therefore,
when installing the meters, the valves should be closed to prevent water
leakage during construction from causing water damage to the building.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image17.png"
style="width:4.15625in;height:3.79167in" />

3.2.5 **Frequency converter and control cabinet installation (Phase 2)**

The intelligent control integrated cabinet is mainly used for frequency
conversion regulation of AHU according to space requirements to achieve
energy-saving control. The cabinet includes frequency converters, DDC
controllers and related electrical components, etc. The control cabinet
is installed beside each AHU in the air conditioning machine room, and
the installation method is mainly wall-mounted.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image18.jpeg"
style="width:5.75in;height:4.3125in" />

3.2.6 **BA system integration and fix (phase 2)**

Currently, the project already has a BA system that integrates and
monitors equipment such as AHU, power, solar energy, ventilation,
elevators, and swimming pools. To save on the construction cost of this
platform, it can be directly connected to the existing BA system to
avoid duplicate investment. The BA system is connected via Ethernet and
uses the standard BACnet/IP protocol. The original manufacturer needs to
provide the connection interface and point table information.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image19.jpeg"
style="width:5.75in;height:3.08333in" />

After an initial investigation of the current system, it was found that
some data are faulty and need to be inspected and repaired by the
original manufacturer.

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\meos-implementation-proposal-for-rixos-premium-saadiyat-island/media/image20.jpeg"
style="width:5.75in;height:3.09375in" />

3.3 **Implementation Schedule**

|         |                                         |           |            |
|:-------:|:---------------------------------------:|:---------:|:----------:|
| **No.** |                Key Task                 |   Start   |    End     |
|    1    |            Kick-off Meeting             | 2025/3/10 | 2025/3/28  |
|    2    |       Digital Delivery: Modeling        | 2025/3/19 | 2025/4/29  |
|    3    |        Cloud Service Deployment         | 2025/4/20 | 2025/4/30  |
|    4    |            IOT Installation             | 2025/5/4  | 2025/5/31  |
|    5    | Digital Delivery: On-site Investigation | 2025/5/7  |  2025/6/2  |
|    6    |  IOT Delivery (Varify Data Accusition   | 2025/5/10 |  2025/6/4  |
|    7    |           业务交付及业务验证            | 2025/5/20 | 2025/6/10  |
|    8    |           业务系统演示及汇报            | 2025/6/10 | 2025/6/15  |
|    9    |           数据收集及业务分析            | 2025/6/15 | 2025/10/30 |

3.4 **Required resources and support**

Digital delivery:

The project needs to provide accurate civil construction and
architectural floor plans, etc. (power and water heating and ventilation
drawings have been provided);

The project needs to provide accurate equipment ledgers, which should be
consistent with the site;

When delivering on-site, the help from local team will be meaningful for
the delivery engineers in each delivery area;

IOT installation:

Provide the existing network architecture diagram and the conditions and
interfaces for Ethernet networking;

For the installation of electricity meters and cold and heat meters, the
project needs to provide local power and water outages, etc. conditions;

A warehouse is needed to store engineering materials and tools;

**Next Step**

[Rixos Software Platform Enhancements: Functionality and Expected
Value](https://ev98q014yo.feishu.cn/docx/FSu5dthfOoYsRHxQFWrc8xUGnpg)
