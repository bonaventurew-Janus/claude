---
type: source
source_type: laptop
title: Documentation_Transfer_SignOff_Protocol A-3.26(390P+)1 (1)
slug: documentation-transfer-signoff-protocol-a-3-26-390p-1-1
created: 2026-05-24
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.85
original_path: 'C:\Users\bonav\Downloads\Janus Slack Download\Documentation_Transfer_SignOff_Protocol A-3.26(390P+)1 (1).pdf'
original_size: 3911893
original_ext: .pdf
category: pdfs
extracted_with: pdftotext
extracted_at: '2026-06-08T02:06:03Z'
extraction_truncated: true
language: en
sensitivity_reason: "Operational SOP for documentation transfer between Persagy and Janus Digital; internal process document with named signatories, classified as department-visible."
---
> **Related:** [[persegy]], [[iso-9001]]

# Documentation_Transfer_SignOff_Protocol A-3.26(390P+)1 (1)

_Extracted from `Downloads/Janus Slack Download/Documentation_Transfer_SignOff_Protocol A-3.26(390P+)1 (1).pdf` on 2026-06-08._

Janus Digital | Standard Operating Procedure



DOCUMENTATION TRANSFER & SIGN-OFF PROTOCOL

Standard Operating Procedure | Workflow Reference



Receiving Entity: Transferring Entity: Effective Date: Version: ISO Reference:



Janus Digital (Dubai, UAE) Persagy 6 February 2026 1.0 ISO 15489-1:2016 (Records Management) / ISO 9001:2015 (QMS)



1. Purpose

This document defines the standard, repeatable workflow for every documentation transfer from Persagy to Janus Digital (Dubai). It establishes the chain of custody from document inventory through final sign-off, in accordance with ISO 15489-1:2016 (Information and Documentation -- Records Management) and ISO 9001:2015 (Quality Management Systems) principles. This protocol does not cover software code or executable file transfers.

2. Scope

This procedure applies to all documentation assets -- including but not limited to product requirement documents (PRDs), design specifications, business plans, quality frameworks, architecture roadmaps, meeting minutes, and associated reference files -- transferred from Persagy to Janus Digital. It must be followed each time a documentation transfer occurs, whether it is the initial handover or any subsequent update. The scope explicitly excludes software source code, compiled binaries, and executable modules.

Confidential | Page 1



Janus Digital | Standard Operating Procedure



3. Key Parties & Signatories

The following individuals are responsible for authorising and confirming each transfer:



Role

Exit Signatory (Senior)

Exit Signatory (Operational)

Entry Signatory (Technical)

Entry Signatory (Final)



Name / Position Dr. Jiang Jiang



Entity Persagy



Yang Yong



Persagy



Rosa Wu



Janus Digital



Bonaventure Wong



Janus Digital



Action

Final authorisation of outbound documentation

Operational preparation and packaging

Verify receipt matches the packing list

Final acceptance and close of transfer loop



Note: The exiting entity requires sign-off from Dr. Jiang above Yang Yong. Both levels must sign before transfer proceeds.



Confidential | Page 2



Janus Digital | Standard Operating Procedure



4. Transfer Workflow (Step-by-Step)

The following table outlines every step in sequence. This process repeats identically for every transfer, including subsequent updates.



Step



Action



Responsible



Details



Establish



1



Transfer Date



Persagy



Record the official date of transfer. This becomes the benchmark date for all document metadata.



Generate



2



Document



Inventory



Persagy / Janus IT



Connect an AI tool (Claude or Gemini) to the source drive. Auto-generate a complete inventory of all documents in the transfer folder using the Documentation Packing List template format.



Record



3



Document



Metadata



Persagy



For each document, record: file name, translated name, description, document type (.docx, .pptx, .xlsx, .pdf, .xmind, .html, etc.), size, SHA-256 hash, and date modified/created. Group by document category and folder path.



4



Complete the



Persagy



Packing List



Populate the Documentation Transfer Packing List template with all inventory data and the Transfer Summary section.



5



Exit Sign-Off



Yang Yong



Yang Yong signs the Exit Sign-Off section, confirming all



(Operational)



(Persagy)



documents are packaged and ready.



Exit Sign-Off



Dr. Jiang



6



(Senior)



Jiang (Persagy)



Dr. Jiang countersigns above Yang Yong, providing final authorisation for the outbound transfer.



7



Execute



Transfer



Persagy



Transfer documents via the agreed method (secure upload, encrypted drive, etc.). Record the transfer method on the Packing List.



Receive &



8



Verify



Documents



Rosa Wu



On behalf of the Head of Development receives the documents and verifies: document count matches the packing list, SHA-256 hashes match, file types and sizes are consistent. Any discrepancy must be flagged before sign-off.



9



Entry Sign-Off (Technical)



Rosa Wu



On behalf of the Head of Development signs the Entry Sign-Off section confirming documents received in good order.



10



Entry Sign-Off (Final)



Bonaventure Bonaventure countersigns, closing the transfer loop and making Wong (Janus) the Packing List the official record.



Archive the



11



Record



Rosa Wu



Store the signed Packing List alongside the received documents. Reference it in any subsequent change documentation. Ensure compliance with ISO 15489-1 retention and disposition requirements.



Confidential | Page 3



Janus Digital | Standard Operating Procedure



5. Handling Subsequent Updates

If Persagy produces updated versions of any previously transferred document, the same workflow (Steps 1 through 11) must be repeated in full. Each update transfer generates its own Packing List and sign-off cycle. This creates a clear record: if an updated version exists but has not been sent through this process, it has not been officially received by Janus Digital. Version control shall follow ISO 15489-1 principles for records integrity and traceability.



6. Post-Transfer: Change Documentation

Once documents are received and signed off, any modifications made by Janus Digital must be documented in a complete README and version-controlled via GitHub. The senior DevOps resource will be responsible for setting up and maintaining this repository. All changes must reference the original Packing List transfer record. Document control practices shall align with ISO 9001:2015 Clause 7.5 (Documented Information).



7. ISO Compliance Framework

This protocol has been designed with reference to the following international standards to ensure documentation integrity, traceability, and quality assurance throughout the transfer lifecycle:



Standard



Title



Applicable Clauses



ISO 15489-1:2016 Information and Documentation Clauses 5 (Policies and Responsibilities), 8



-- Records Management



(Records Processes), 9 (Monitoring and Auditing)



ISO 9001:2015



Quality Management Systems -- Requirements



Clause 7.5 (Documented Information), Clause 8.4 (Control of Externally Provided Processes)



ISO 27001:2022



Information Security Management Systems



Annex A.8 (Asset Management), Annex A.5.10 (Acceptable Use of Information)



8. Visual Workflow Summary

Below is the simplified sign-off chain that applies to every transfer:

PERSAGY SIDE

Yang Yong prepares & signs  Dr. Jiang Jiang authorises & countersigns  TRANSFER EXECUTED 

JANUS DIGITAL SIDE

Rosa Wu verifies & signs  Bonaventure Wong accepts & countersigns



Confidential | Page 4



Janus Digital | Standard Operating Procedure



 LOOP CLOSED | RECORD ARCHIVED 



9. Document Control



Version



Date



Author



1.0



6 February 2026 Rosa Wu



Change Description

Initial version -- Documentation Transfer protocol based on ISO 15489-1 and ISO 9001 methodology.



Confidential | Page 5



Janus Digital | Standard Operating Procedure



10. Sign-off & Final Acceptance

By signing below, all parties confirm that they have followed the SOP process and that the documentation has been handed over according to the requirements.



Transferring Entity (Persagy)

Operational Signatory:

Name: Yang Yong



Receiving Entity (Janus Digital)

Receiving Signatory:

Name: Rosa Wu



Signature: ____________________ Date:____________________



Signature: ____________________ Date:____________________



Transferring Entity Signatory: Name: Dr. Jiang Jiang



Receiving Entity Signatory: Name: Bonaventure Wong



Signature: ____________________ Date:____________________



Signature: ____________________ Date:____________________



Confidential | Page 6



File Name



Translated Name



  BDTP



.pptx



20220119- BDTP Product Team - Work Summary 20220119 - Physics World Team.pptx







Product Development Improvement Items -



_-_20260101.docx

BDTP2024



20260101.docx BDTP R&D 2024 Annual Work Summary -



-20250115.docx

X



20250115.docx X Platform Technology Roadmap - BDTP -



-BDTP-2025Q2.docx



2025Q2.docx



Type



MIME type



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP-



-2022 -20220219.pptx



BDTP - Physics World Group - 2022 Annual



Plan and Short-Term Goals -



20220219.pptx



PPT (.pptx)



 2022



. 2022 Q1 Developer Platform Retrospective



application/vnd.openxmlformats-officedo cument.presentationml.presentation

application/vnd.openxmlformats-officedo



xlsx



Summary.xlsx



 BDTP -2025.docx



BDTP Product Development Process Problem Review and Analysis - 2025.docx



 BDTP-ADM_v0.5.0_ -20220106.pptx



BDTP-ADM_v0.5.0_ version project kick-off meeting - 20220106.pptx







Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo



-2022.docx



Developer Platform Q2 Plan - 2022.docx Word (.docx) cument.wordprocessingml.document



-20230621.docx 

20220125.pptx



_20220218.pptx



_20220408.pptx



Instantiation Architecture Thinking 20230621.docx

Digital Twin Business Unit Annual Plan 20220125.pptx

Yushu Digital Twin Strategy Promotion_20220218.pptx

Yushu Digital Twin Business Planning_20220408.pptx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



 Developer Platform Annual Plan -2022.docx 2022.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 BDTP



-20211210.pptx BDTP Master Plan - 20211210.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



3.docx



Quality 3-Year Plan.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx BDTP20220-119.pptx 



Quality Project Framework.xlsx



Excel (.xlsx)



BDTP Product Group (Quality & Technology



Group) Work Summary 20220119.pptx



PPT (.pptx)



application/vnd.openxmlformats-officedo cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo cument.presentationml.presentation



2022.docx 

0115+0228.docx



0330+0430.docx



0630+0730.docx



Quality 2022 Annual Plan.docx

Data service capability objectives 0115+0228.docx

Data service capability target 0330+0430.docx

Data service capability targets 0630+0730.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/00-



  2/26/2026 4,546.91



/



  /Original Folder/BDTP



/00-



  2/26/2026 148.90



/



  /Original Folder/BDTP



/00-



  2/26/2026 635.76



/



  /Original Folder/BDTP



/00-



  2/26/2026 7,714.92



/



  /Original Folder/BDTP



/00-



  2/26/2026 4,801.77



/



2/26/2026



  /Original Folder/BDTP



/00-



  12.58



/



2/26/2026



9.11 /Origina/l Folder/BDTP/00-



  /Original Folder/BDTP



/00-



  2/26/2026 2,908.63



/



2/26/2026



  /Original Folder/BDTP



/00-



 275.45



/2022



2/26/2026



  /Original Folder/BDTP



/00-



 63.23



/2022



  /Original Folder/BDTP



/00-



 2/26/2026 26,076.38



/2022



  /Original Folder/BDTP



/00-



 2/26/2026 19,285.35



/2022



  /Original Folder/BDTP



/00-



 2/26/2026 36,345.03



/2022



2/26/2026



  /Original Folder/BDTP



/00-



 10.02



/2022



  /Original Folder/BDTP



/00-



 2/26/2026 15,971.81



/2022



  /Original Folder/BDTP



/00-



  2/26/2026 469.66



/2022/



2/26/2026



  /Original Folder/BDTP



/00-



  6.52



/2022/



  /Original Folder/BDTP



/00-



  2/26/2026 3,780.73



/2022/



2/26/2026



  /Original Folder/BDTP



/00-



  7.78



/2022/



  /Original Folder/BDTP



/00-



  2/26/2026 701.63



/



  /Original Folder/BDTP



/00-



  2/26/2026 919.32



/



  /Original Folder/BDTP



/00-



  2/26/2026 1,251.84



/



File Name



0530+0630.docx



0730+0830.docx

  BDTP_ _ShowCase_

(1).xmind



0115+0228-2.docx



0930+1030.docx



Translated Name



Type



MIME type



Data service capability targets 0530+0630.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Data service capability targets 0730+0830.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



BDTP_Delivery_ShowCase_Outline(1).xmi



nd



xmind



application/x-zip



Data service capability target 0115+0228-2.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Data service capability target 0930+1030.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 20231023-X



.xmind







1109.docx





1230+0120.docx





0430+0530.docx



20231023-X Platform Function Overview.xmind

Data Service Driving Session (Looking Back at 1109) .docx

Data service capability target 1230+0120.docx

Data service capability targets 0430+0530.docx



xmind



application/x-zip



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



2022-.xlsx 

0115+0228-1.docx

_

0830+0930.docx



2022 Annual Plan - Physics World Group.xlsx

Data service capability target 0115+0228-1.docx

Copy_Data Service Capability Target 0830+0930.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



--v1.0.url



-v1.0.docx 20220115--.

docx



--v1.0.url



.docx



 OpenAPI



.docx



-v1.0.docx



-v1.0.docx



  Dictionary Editor - Product Design - v1.0.url



/



text/x-url



Low-code platform product design v1.0.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



20220115-Developer Platform-License Configuration.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Requirements Management - Product Design - v1.0.url



  /



text/x-url



System Diagram Product Design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



OpenAPI Gateway Authentication Solution.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Data Validation Product Design - v1.0.docx Word (.docx) cument.wordprocessingml.document



Business Document Product Design v1.0.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.html



Community interaction and Q&A posting page.html



/



text/html



.html



  Community interaction details page.html



/



text/html



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/00-



  2/26/2026 1,575.79



/



  /Original Folder/BDTP



/00-



  2/26/2026 1,251.15



/



  /Original Folder/BDTP



/00-



  2/26/2026 321.52



/



  /Original Folder/BDTP



/00-



  2/26/2026 704.17



/



  /Original Folder/BDTP



/00-



  2/26/2026 976.18



/



2/26/2026



  /Original Folder/BDTP



/00-



  49.95



/



  /Original Folder/BDTP



/00-



  2/26/2026 413.89



/



  /Original Folder/BDTP



/00-



  2/26/2026 347.68



/



  /Original Folder/BDTP



/00-



  2/26/2026 1,031.35



/



2/26/2026



9.90 /Origina/l Folder/BDTP/00-



  /Original Folder/BDTP



/00-



  2/26/2026 702.30



/



  /Original Folder/BDTP



/00-



  2/26/2026 977.42



/



2/26/2026



  /Original Folder/BDTP



/20-



  0.11



/10-PRD/



  /Original Folder/BDTP



/20-



  2/26/2026 641.64



/10-PRD/



2/26/2026



  /Original Folder/BDTP



/20-



  6.18



/10-PRD/



2/26/2026



  /Original Folder/BDTP



/20-



  0.11



/10-PRD/



  /Original Folder/BDTP



/20-



  2/26/2026 355.30



/10-PRD/



  /Original Folder/BDTP



/20-



  2/26/2026 202.41



/10-PRD/



  /Original Folder/BDTP



/20-



  2/26/2026 113.90



/10-PRD/



  /Original Folder/BDTP



/20-



  2/26/2026 674.26



/10-PRD/



2/26/2026



32.78 /Origina/1l0F-oPlRdeDr//BDPTRPD/20220216/20-



2/26/2026



29.23 /Origina/1l0F-oPlRdeDr//BDPTRPD/20220216/20-



File Name



Translated Name



Type



MIME type



start_c_1.html

.html



start_c_1.html

There is currently no reply page for community discussions.



  /



text/html



  /



text/html



.html



Community interaction homepage.html



  /



text/html



.html



homepage.html



  /



text/html



start.html



start.html



  /



text/html



start_with_pages.html



start_with_pages.html



  /



text/html



index.html



index.html



  /



text/html



.html



  The business rules open the page (html).



/



text/html



.html



Community Q&A posting page.html



  /



text/html



 API



-v1.0.docx



API Documentation Product Design v1.0.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



v2.0[PRD].docx wiki---.

docx



Research and Development Support v2.0 [PRD].docx

wiki backend - rules editing - missing functionality.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



[PRD].docx



Research and Development Support Synchronization Tool [PRD].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  API .docx



Data Services (formerly API documentation) section content display.docx



NR-W04..



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo



docx



NR-W04. Data Calculation Rule Editor.docx Word (.docx) cument.wordprocessingml.document



 NR-O2O



.docx



NR-O2O Naming Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 NR-W01.SOP .docx



NR-W01.SOP Production.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 NR-Relationship Diagram Template



NR-



.docx Validation Editor.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



0.17 /Origina/1l0F-oPlRdeDr//BDPTRPD/20220216/20-



2/26/2026



19.51 /Origina/1l0F-oPlRdeDr//BDPTRPD/20220216/20-



2/26/2026



60.24 /Origina/1l0F-oPlRdeDr//BDPTRPD/20220216/20-



2/26/2026



14.78 /Origina/1l0F-oPlRdeDr//BDPTRPD/20220216/20-



2/26/2026



6.35 /Origina/1l0F-oPlRdeDr//BDPTRPD/20220216/20-



2/26/2026



0.17 /Origina/1l0F-oPlRdeDr//BDPTRPD/20220216/20-



2/26/2026



6.35 /Origina/1l0F-oPlRdeDr//BDPTRPD/20220216/20-



2/26/2026



6.36 /Origina/1l0F-oPlRdeDr//BDPTRPD/20220216/20-



2/26/2026



58.18 /Origina/1l0F-oPlRdeDr//BDPTRPD/20220216/20-



  /Original Folder/BDTP



/20-



   2/26/2026 1,145.59



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 2,154.33



/10-PRD/



/



2/26/2026



  /Original Folder/BDTP



/20-



   9.53



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 27,904.71



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 977.38



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 43,543.26



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 4,829.89



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 10,175.76



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 849.08



/10-PRD/



/



File Name



Translated Name



Type



MIME type



NR2-.0.docx-



NR-Delivery Configuration Production-Power Supply and Distribution Relationship Delivery 2.0.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 NR-IOT



.docx



NR-IOT Editor.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



NR-.docx



NR - Standard Precision for Object Instances.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 NR-W20.



NR-W20. Data Requirements Criteria .docx Tool.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 NR-W07.



.docx



NR-W07. Service Scope Production.docx



. Content production tool workflow,



docx



supplementary modifications.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



NR-.docx



NR-Space-based Equipment Cognition.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 NR-W03.



.docx



.docx



NR-W09..docx



application/vnd.openxmlformats-officedo NR-W03.Verification Rules Generation.docx Word (.docx) cument.wordprocessingml.document



Suggestions for External Editor Integration



application/vnd.openxmlformats-officedo



with Version Management Process.docx Word (.docx) cument.wordprocessingml.document



NR-W09. Service Scope and Data Linkage



application/vnd.openxmlformats-officedo



with Other Editors.docx



Word (.docx) cument.wordprocessingml.document



 NR-W05.



.docx



NR-W05. Acceptance Standards for Production.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 NR-W06.



.docx



NR-W06.Standard Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Developer Platform - Menu and Permission



application/vnd.openxmlformats-officedo



_



.xlsx Details.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



 NR-W08.



.docx



NR-W08. Delivery Configuration for Production.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 NR-Device Object Delivery Configuration



application/vnd.openxmlformats-officedo



NR-



.docx for Production.docx



Word (.docx) cument.wordprocessingml.document



 NR-W02.FAQ .docx



NR-W02.FAQ Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



NR-.docx



NR-Configuration File Generation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Relationship instance delivery of .xlsx corresponding software functions.xlsx



  app .xlsx



Equipment group app delivery points that need supplementary information.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Dictionary Filtering and Display Format Changes.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Control of custom information points.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change Date Size(KB)



Description



  /Original Folder/BDTP



/20-



   2/26/2026 1,108.66



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 6,236.65



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 3,047.81



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 4,173.11



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 60,545.95



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 2,637.19



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 2,549.70



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 10,480.53



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 169.57



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 189.64



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 2,361.27



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 15,366.64



/10-PRD/



/



2/26/2026



77.00 /Origina/1l0F-oPlRdeDr//BDTP//20-



  /Original Folder/BDTP



/20-



   2/26/2026 103,038.36



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 4,829.83



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 2,550.18



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/26/2026 3,520.72



/10-PRD/



/



2/26/2026



27.60 /Origina/1l0F-oPlRdeDr//BDTP//20-/



2/26/2026



3.53 /Origina/1l0F-oPlRdeDr//BDTP//20-/



2/26/2026



27.25 /Origina/1l0F-oPlRdeDr//BDTP//20-/



2/26/2026



775.79 /Origina/1l0F-oPlRdeDr//BDTP//20-/



File Name



Translated Name



Type



MIME type



.xlsx



Relationship Delivery Functionality Node.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  10 DTX .xlsx



October DTX-compatible content tools and



application/vnd.openxmlformats-officedo



features pending business confirmation.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Tools Problem Form.xlsx



 .xlsx



Default parameters for persistent computation rule information type.xlsx



. List of personnel whose service scope



xlsx



needs to be confirmed.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Task generation rules.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  Content Production Tools August Product



application/vnd.openxmlformats-officedo



8



.xlsx Plan.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



.docx



Pipeline Problems.docx



  DTX2.0 .docx



(DTX2.0) provides the ability to delete buildings and floors.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-20250710.docx



Binjiang Project Issues - 20250710.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX.docx



DTX - Delivery Risks: Whether an inventory



check is necessary needs to be



application/vnd.openxmlformats-officedo



determined.docx



Word (.docx) cument.wordprocessingml.document



  DTX.docx



DTX



DTX Delivery Target Risk: DTX is currently unable to deliver.docx



 DTX-



.docx



DTX - Delivery Risk: Space-type packages can only be delivered using standard methods.docx



  DTX-



Revit .docx



DTX - Heterogeneous Model Handling: Error Handling Instructions for Heterogeneous Revit Model Families.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-



. DTX - Delivery Risk: Occurrence of Process



application/vnd.openxmlformats-officedo



docx



Object Classes.docx



Word (.docx) cument.wordprocessingml.document



DTX.

docx



DTX Delivery Risks: Delivery Conditions Description.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX.docx



DTX - Delivery Risk: Delivery Can Only Be



application/vnd.openxmlformats-officedo



Made in a Specific Way.docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



5.71 /Origina/1l0F-oPlRdeDr//BDTP//20-/



2/26/2026



3.40 /Origina/1l0F-oPlRdeDr//BDTP//20-/



2/26/2026



15.06 /Origina/1l0F-oPlRdeDr//BDTP//20-/



2/26/2026



4.46 /Origina/1l0F-oPlRdeDr//BDTP//20-/



2/26/2026



4.51 /Origina/1l0F-oPlRdeDr//BDTP//20-/



2/26/2026



22.18 /Origina/1l0F-oPlRdeDr//BDTP//20-/



2/26/2026



5.66 /Origina/1l0F-oPlRdeDr//BDTP//20-/



  /Original Folder/BDTP



/20-



 2/26/2026 4,782.00



/10-PRD/DTX2.0



  /Original Folder/BDTP



/20-



 2/26/2026 2,540.40



/10-PRD/DTX2.0



  /Original Folder/BDTP



/20-



 2/26/2026 5,804.74



/10-PRD/DTX2.0



2/26/2026



5.24 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



2/26/2026



5.06 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



2/26/2026



5.06 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



2/26/2026



4.62 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



2/26/2026



5.14 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



2/26/2026



4.87 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



2/26/2026



5.10 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



File Name



Translated Name



  DTX  ".docx



Revit "



DTX - Delivery Risk: The delivery target in the customer's Revit model has a delivery accuracy of "no model, no coordinates".docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-



. DTX - Delivery Risks: Simplified Group



docx



Delivery Recommended.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-



.docx



DTX - Delivery Risks: Understanding the



management precision required for different



application/vnd.openxmlformats-officedo



spatial areas of the client. (docx)



Word (.docx) cument.wordprocessingml.document



  DTX-



-



.xlsx



DTX - Product Settings - Instructions for Importing Configuration Files.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 DTX-



.docx



DTX - Delivery Risk: Misunderstanding



exists, delivery can only be made according



application/vnd.openxmlformats-officedo



to the standard definition.docx



Word (.docx) cument.wordprocessingml.document



 DTX.docx



DTX - Delivery Target Risks: No Need for Digital Delivery.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-



. DTX - Delivery Risk: Only Simple Group



docx



Delivery is Possible.docx



  DTX2.0 .docx



The Necessity of Model Modification When Migrating Historical Projects to DTX 2.0.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  DTX_



1.x2.0 .xlsx DTX_Migration Rules (1.x2.0).xlsx



1.02.0

v2.png



Project Migration 1.0 Project Process Analysis 2.0 v2.png



1.02.0.

graffle



Project Migration 1.0 and Project Process Analysis 2.0 (graffle)



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

 (PNG) image/png

 application/x-zip



.xmind



.docx



.xlsx DTX2.0.d_ocx



 DTX2.0_



.docx



DTX.docx



Calculation and analysis based on different



working conditions.xmind



xmind



application/x-zip



Backend configuration data table organization.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Automatic scheduling calculation.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



DTX2.0_Lightweight Model Real-time Display of North Pointer.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX2.0_Data Source Summary.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Knowledge Requirements and DTX Unified



application/vnd.openxmlformats-officedo



Conventions.docx



Word (.docx) cument.wordprocessingml.document



Change Date Size(KB)



Description



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



5.04 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



5.18 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



5.17 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



15.15 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



5.10 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



4.81 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



5.21 /Origina/1l0/F-oPlRdeDr//DBDTXT2P.0/DTX/20-



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/



 99.95



1,626.87 /Orig/iDnaT/1lX0F-oPlRdeDr//DBDTXT2P.0//20-



518.65 /Orig/iDnaT/1lX0F-oPlRdeDr//DBDTXT2P.0//20-



111.35 /Orig/iDnaT/1lX0F-oPlRdeDr//DBDTXT2P.0//20-



8.59 /Orig/ina/1l0F-oPlRdeDr//DBDTXT2P.0//20-



  /Original Folder/BDTP



/20-



 4.76



/10-PRD/DTX2.0/DTX_v2.0



  /Original Folder/BDTP



/20-



 6.04



/10-PRD/DTX2.0/DTX_v2.0



  /Original Folder/BDTP



/20-



 5.97



/10-PRD/DTX2.0/DTX_v2.0



  /Original Folder/BDTP



/20-



 118.56



/10-PRD/DTX2.0/DTX_v2.0



  /Original Folder/BDTP



/20-



 2,855.72



/10-PRD/DTX2.0/DTX_v2.0



File Name



Translated Name



Type



MIME type



 Problems were found during the phase data



application/vnd.openxmlformats-officedo



.docx calculation and testing.docx



Word (.docx) cument.wordprocessingml.document



 2.0-S2.docx



2.0-S2-Mechanical and Electrical Verification, Summary of Special Delivery Methods.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX.url



  Knowledge requirements and DTX unified



conventions.url



/



text/x-url



.url



The sorting rules are uniformly agreed upon.url



  /



text/x-url



 DTX-App_



.docx



DTX-App_Application Framework.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xmind



Console structure.xmind



xmind



application/x-zip



 DTX2-



.docx



DTX2-3D Console.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-App_



.docx



DTX-App_Offline Data Synchronization.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-App_



2.url



DTX-App_Offline Data Synchronization 2.url



  /



text/x-url



 DTX-APP_



.docx DTX-APP_Civil Space Verification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-APP_ .docx



DTX-APP_Viewing and Delivering Object Information.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-APP_



. DTX-APP_Model Display and Basic



docx



Functions.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-App



2.url



DTX-App Civil Engineering Space Verification 2.url



  /



text/x-url



 DTX-App_    .url



DTX-App_Equipment Piping Inspection and



Equipment Delivery. url



/



text/x-url



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/20-



 2/26/2026 5,654.91



/10-PRD/DTX2.0/DTX_v2.0



2/26/2026 2/26/2026 2/26/2026 2/26/2026

2/26/2026

2/26/2026

2/26/2026

2/26/2026



  /Original Folder/BDTP



/20-



 1,628.11



/10-PRD/DTX2.0/DTX_v2.0



  /Original Folder/BDTP



/20-



 0.11



/10-PRD/DTX2.0/DTX_v2.0



  /Original Folder/BDTP



/20-



 0.11



/10-PRD/DTX2.0/DTX_v2.0



  /Original Folder/BDTP



/20-



 3,811.88



/10-PRD/DTX2.0/DTX_v2.0/DTX-App



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/  10.91



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/  4.50



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/  4,238.84



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/  0.11



   /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step-2



2/26/2026 50,375.59 _



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step-2



6,277.68 _



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step-2



6,921.26 _



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step-2



0.11 _



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step-2



0.11 _



&



File Name



Translated Name



Type



MIME type



 DTX-App    2.url



DTX-App Equipment Piping Inspection and



Equipment Delivery 2.url



/



text/x-url



DTX-APP_.

docx



DTX-APP_Online Management of Drawing



application/vnd.openxmlformats-officedo



Verification.docx



Word (.docx) cument.wordprocessingml.document



 DTX-App_ .docx



DTX-App_Equipment Piping Inspection and



application/vnd.openxmlformats-officedo



Equipment Delivery.docx



Word (.docx) cument.wordprocessingml.document



 DTX-APP_



.docx



application/vnd.openxmlformats-officedo DTX-APP_Other Relationship Delivery.docx Word (.docx) cument.wordprocessingml.document



. Manually delivered relationships and



xmind



automatically calculated relationships.xmind xmind



application/x-zip



 DTX-App_



DTX-App_Power Supply and Distribution



application/vnd.openxmlformats-officedo



.docx Relationship Delivery.docx



Word (.docx) cument.wordprocessingml.document



  _DTX-App_   1016 .docx



Copy_DTX-App_Reverse Pipeline Delivery



application/vnd.openxmlformats-officedo



Design [1016].docx



Word (.docx) cument.wordprocessingml.document



   DTX-App-



DTX-App-Reverse Pipeline Delivery Design



2.url 2.url



/



text/x-url



DTX-App_.

docx



DTX-App_Reverse Pipeline Delivery Design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 .xmind



The impact of equipment adjustments on engineering relationship line data.xmind



 DTX2.0-PRD-



.docx



DTX2.0-PRD-Standard Template.docx



  _PRD_ .docx



Standardized PRD Template.docx



xmind



application/x-zip



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Revit



.docx



Revit Client.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step-2



0.11 _



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step-2



2,294.35 _



&



   /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step-2



2/26/2026 129,651.20 _



&



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step6-

2/26/2026 12,467.47



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step6-

7.39



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step5-

2/26/2026 21,215.17



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step3-

2/26/2026 95,028.11



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step3-

0.11



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step3-

2/26/2026 94,038.60



   /Original Folder/BDTP



/20-



2/26/2026 2/26/2026 2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-App/Step3-

7.35



  /Original Folder/BDTP



/20-



  1,577.28



/10-PRD/DTX2.0/DTX_v2.0/PRD



  /Original Folder/BDTP



/20-



  9.19



/10-PRD/DTX2.0/DTX_v2.0/PRD



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



2/26/2026 37,161.12 A_v2.x



File Name



Translated Name



Type



MIME type



 Revit



2.url



Revit.docx



Revit client 2.url

Revit Heterogeneous Model Conversion Tool.docx



  /



text/x-url



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xmind Revit.url



Production rules main page.xmind

Revit heterogeneous model conversion tool. url



xmind



application/x-zip



  /



text/x-url



2.xmind



Production Rules Main Page 2.xmind



xmind



application/x-zip



 Revit



_v2.1.xlsx Revit Model Data Parsing Rules_v2.1.xlsx



  A _v2.1.xlsx



[Minimum Checklist Modeling] Tool A Single-Layer Model Problem Checklist Template_v2.1.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  A _v2.1.xlsx



[Full Modeling] Tool A Single-Layer Model



application/vnd.openxmlformats-officedo



Problem Checklist Template_v2.1.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



  ARevit



application/vnd.openxmlformats-officedo _v2.2.xlsx ARevit Model Check Items Tool_v2.2.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



.url



Untitled Mind Map.url



/



  A   _v2.1



.xlsx



[Heterogeneous] Tool A Single-Layer Model



Problem Checklist Template_v2.1



[Deprecated].xlsx



Excel (.xlsx)



text/x-url

application/vnd.openxmlformats-officedo cument.spreadsheetml.sheet



  ARevit



_v2.1.xlsx AREvit Model Check Items Tool_v2.1.xlsx



Revit

_v2.1.xlsx



Heterogeneous Conversion Tool Revit Model Inspection Items_v2.1.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 Heterogeneous Model General _v1.0.xlsx Transformation Rules_v1.0.xlsx [Heterogeneous] Heterogeneous Model

 Conversion Tool Single-Layer Model _v2.1.xlsx Problem Checklist Template_v2.1.xlsx



 530Revit .xmind



Potential problems after converting Revit data to project data (530).xmind



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



xmind



application/x-zip



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



0.11 A_v2.x



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 7,340.48 A_v2.x/



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 12.67 A_v2.x/



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 0.11 A_v2.x/



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 12.58 A_v2.x/



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 3,099.37 A_v2.x/



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  33.23 A_v2.x/



/A



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  39.71 A_v2.x/



/A



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  222.70 A_v2.x/



/A



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  0.11 A_v2.x/



/A



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  31.17 A_v2.x/



/A



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  221.59 A_v2.x/



/A



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  104.06 A_v2.x/



/



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  303.41 A_v2.x/



/



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  34.05 A_v2.x/



/



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 7.90 A_v2.x/Revit



File Name



Translated Name



Type



MIME type



.xmind



Heterogeneous model conversion tool.xmind



xmind



application/x-zip



530.xlsx



Minimum modeling list range 530.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 Revit



Revit Model Recognizable Model .xlsx Range.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



APP.xlsx 53.0xmind



APP Modification Features.xlsx

530 Full Model Deployment Data Processing and Impact.xmind



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



xmind



application/x-zip



.docx



Risk.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Framework Diagram.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Reverse Piping Engineering Data Table Definition.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Screenshots of the heterogeneous model



application/vnd.openxmlformats-officedo



conversion tool.docx



Word (.docx) cument.wordprocessingml.document



 Revit



.xmind Revit full-delivery product features.xmind xmind



application/x-zip



Revit.xlsx 53.0xlsx



Revit Full Delivery Work Breakdown.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Historical project modeling scope handling



application/vnd.openxmlformats-officedo



during 530 launch.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



.xmind



The problem of full model.xmind



xmind



application/x-zip



.png



Asset disposal process.png



 (PNG) image/png



 DTX-



.png



DTX-dot maintenance.png



 (PNG) image/png



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 8.16 A_v2.x/Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 12.42 A_v2.x/Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 5.17 A_v2.x/Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 4.48 A_v2.x/Revit



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 2/26/2026 1,489.02 A_v2.x/Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 5.86 A_v2.x/Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 195.39 A_v2.x/Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 6.57 A_v2.x/Revit



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 2/26/2026 2,197.55 A_v2.x/Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 26.27 A_v2.x/Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 276.74 A_v2.x/Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 154.31 A_v2.x/Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 541.38 A_v2.x/Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  /



 1,615.39 +DTXWeb+DTXPad



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  /



 1,508.76 +DTXWeb+DTXPad



File Name



Translated Name



Type



MIME type



-APP.png



Asset Disposal - APP.png



 (PNG) image/png



_Web.png



Asset Disposal_Web.png



 (PNG) image/png



   Content Production Tools - Delivery Guide



-



.png Production.png



(PNG) image/png



.png



Customer data recognition.png



 (PNG) image/png



.png



Maintaining property zoning.png



 (PNG) image/png



 DTX-Web_ .xmind



DTX-Web_Data Quality Inspection Function



Structure.xmind



xmind



application/x-zip



 DTX-Web_Excel .docx



DTX-Web Excel Ledger's Native



application/vnd.openxmlformats-officedo



Capabilities and Common Functions.docx Word (.docx) cument.wordprocessingml.document



 DTX-Web_ .docx



DTX-Web Overview of Information Point Types and Editing Methods.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



  "



"



.docx



DTX-Web_Computing Functionality Points,



application/vnd.openxmlformats-officedo



Added "Queued" Interface Display.docx Word (.docx) cument.wordprocessingml.document



 DTX-web_



.docx



DTX-web_page framework.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx DTX-Web Data Quality Inspection.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Restaurant Section.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



application/vnd.openxmlformats-officedo DTX-Web_Drawing Data Management.docx Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  /



 2,948.35 +DTXWeb+DTXPad



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  /



 4,632.18 +DTXWeb+DTXPad



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  /



 1,034.94 +DTXWeb+DTXPad



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  /AI



 3,863.05 DTXWeb



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  /



 2/26/2026 10,604.16 DTXWeb



   /Original Folder/BDTP



/20-



2/26/2026



9.10 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB



   /Original Folder/BDTP



/20-



2/26/2026 1,500.97 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB



   /Original Folder/BDTP



/20-



2/26/2026 2,147.75 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB



   /Original Folder/BDTP



/20-



2/26/2026



178.42 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB



   /Original Folder/BDTP



/20-



2/26/2026 10,375.95 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB



   /Original Folder/BDTP



/20-



2/26/2026 5,577.62 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



424.27 2-



&



   /Original Folder/BDTP



/20-



  2/26/2026



/10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



352.56 2-



&



File Name



Translated Name



Type



MIME type



 DTX-Web_



.docx



DTX-Web_Parking Zones.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_ .url



DTX-Web_Project Standard Modeling Scope Settings.url



  /



text/x-url



DTRXe-vWiteb_.docx 



DTX-Web_Whole Building Inspection and Piping Generation (Whole Building Inspection in Revit Model).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_Revit



.docx DTX-Web_Revit Model Issues.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.url



  DTX-Web Project Modeling Standards.url



/



text/x-url



 DTX-Web_



.docx



DTX-Web_Delivery Silo.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



application/vnd.openxmlformats-officedo DTX-Web_Degenerate Group Delivery.docx Word (.docx) cument.wordprocessingml.document



DTX-Web_.

docx



DTX-Web_Inventory Target Data Processing.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx DTX-Web_Stage Data Calculation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.url



  DTX-Web - Phase Data Calculation URL



/



text/x-url



 DTX-Web_



.docx



DTX-Web_Air Conditioning Control Zone.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Fire Compartmentation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



3,835.19 2-



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



0.11 2-



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



3,729.68 2-



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



6,605.85 2-



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



0.11 2-



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



4,489.47 2-



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



4,691.53 2-



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



6,223.37 2-



&



   /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



2/26/2026 13,155.50 2-



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



0.11 2-



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



321.77 2-



&



   /Original Folder/BDTP



/20-



  2/26/2026



/10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



566.89 2-



&



File Name



Translated Name



Type



MIME type



 DTX-Web_



.docx



DTX-Web_Data Publishing.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



application/vnd.openxmlformats-officedo DTX-Web_Asset Ledger Explanation.docx Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.url



DTX-Web_Data Publishing URL



  /



text/x-url



 DTX-Web_



DTX-Web_Relationship Diagram Template



application/vnd.openxmlformats-officedo



.docx Validation.docx



Word (.docx) cument.wordprocessingml.document



 DTX-Web



DTX-Web Temporary Manual Delivery .url Relationship.url



  /



text/x-url



 DTX-Web



DTX-Web Delivery Control and .docx Inspection.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Building Floors.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_v2.x.



application/vnd.openxmlformats-officedo



docx



DTX-Web_Main Function Area [v2.x].docx Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Project Information.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Delivery Target Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_ .docx



DTX-Web_Project Information and Delivery



application/vnd.openxmlformats-officedo



Scope Configuration.docx



Word (.docx) cument.wordprocessingml.document



 DTX-Web_O2O



.docx DTX-Web_O2O Naming Rules.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

5,507.64 11-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

6,763.85 11-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

0.11 11-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

5,556.60 10-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

0.11 10-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2,633.25 5-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

827.66 1-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

781.47 1-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

519.46 1-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

7.03 1-



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2/26/2026 24,435.65 1-



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2/26/2026 4,465.72 1-



File Name



Translated Name



Type



MIME type



 DTX-Web_



.docx



DTX-Web_Project Documentation Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  DTX-Web_ .docx



-



DTX-Web_Project Delivery Scope - Object



application/vnd.openxmlformats-officedo



Quantity Required.docx



Word (.docx) cument.wordprocessingml.document



 DTX-Web_  WS1.AI___DY144 .docx



DTX-Web_Static Existing Information (WS1.AI___DY144).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



. DTX-Web_Delivery Target Identification and



application/vnd.openxmlformats-officedo



docx



Verification.docx



Word (.docx) cument.wordprocessingml.document



DTX-Web_.

docx



DTX-Web_Project Delivery Scope View.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_.

docx



DTX-Web_Project Delivery Standards Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



2.url



Pipeline calculation, inspection, and generation 2.url



  /



text/x-url



  DTX-Web_ .docx



(Deprecated) DTX-Web_Pipeline Segment



Engineering Data Processing (Calculation



application/vnd.openxmlformats-officedo



and Inspection).docx



Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Delivery Based on Work Conditions.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



2.url



  Calculation of riser pipes spanning multiple



floors 2.url



/



text/x-url



DTX-Web_.

docx

DTX-Web_.

docx



DTX-Web_Horizontal Pipe Path Optimization.docx

DTX-Web_Pipeline Calculation, Checking, and Generation (Automatic Generation of Horizontal and Vertical Pipe Segments).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

1,023.41 1-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

1,933.81 1-



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2/26/2026 10,173.17 1-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

8,558.44 1-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2,843.97 1-



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2/26/2026 12,813.51 1-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

0.11 3-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2,424.80 3-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

1,270.90 3-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

0.11 3-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

1,314.57 3-



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2/26/2026 3,715.76 3-



File Name



Translated Name



Type



MIME type



.xmind



Incremental reverse pipeline generation.xmind



xmind



application/x-zip



 Valve, air vent, and terminal .xmind inventory.xmind



xmind



application/x-zip



 DTX-Web_



.docx



DTX-Web_Manual Delivery Relationship.docx



DTX-Web_.

docx



DTX-Web_Delivery of Mechanical and Electrical Equipment Information.docx



DTX-Web_.

docx



DTX-Web_Delivery Property Zoning Information.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



DTX-Web_Control Device Group .url Generation URL



  /



text/x-url



 DTX-Web_



.docx



DTX-Web_System Generation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.url



DTX-Web delivers virtual objects. url



  /



text/x-url



 DTX-Web_



.docx



application/vnd.openxmlformats-officedo DTX-Web_Delivering Virtual Objects.docx Word (.docx) cument.wordprocessingml.document



 DTX-Web_



DTX-Web_Control Device Group .docx Generation.docx



DTX-Web_.

docx



DTX-Web_Virtual Object Computation Scope.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



DTX-Web_Virtual Object Calculation .url Scope.url



  /



text/x-url



Change



Date Size(KB)



Description



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



99.00 3-



/XMIND



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



98.64 3-



/XMIND



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

1,425.10 6-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

3,012.73 9-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2,608.04 9-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

0.11 7-



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2/26/2026 15,614.62 7-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

0.11 7-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

3,150.86 7-



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2/26/2026 13,274.74 7-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

3,586.39 7-



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

0.11 7-



File Name



Translated Name



Type



MIME type



 DTX-Web_



.url



DTX-Web system generated URL



DTX2.0_.

docx



DTX2.0_Data Monitoring and Stage Status.docx



  /



text/x-url



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx



Phase verification monitoring data range.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 DTX-Web_



.docx



application/vnd.openxmlformats-officedo DTX-Web_All Relationships Overview.docx Word (.docx) cument.wordprocessingml.document



.docx



Deliverables Statistics.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx



Results Statistical Table Template.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 DTX-Web_



.docx



DTX-Web Product Settings.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  [ ]



[Deprecated] Automatic Calculation of .xlsx Monitoring Data Range.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  DTX-Web_ AI .docx



(Deprecated) DTX-Web_Intelligent Assistant (AI).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  DTX-Web_ Excel .docx



DTX-Web_Convert Excel Ledgers to Meili Snow Mountain Spreadsheet [Deprecated].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  IOT2.0 1225 .docx



IoT 2.0 Rectification and Iteration 1225.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 IOT2.0



IoT 2.0 Protocol-Based Pointer .docx Requirement Statistics.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

0.11 7-



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/  6,786.56



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/  6.04



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/  964.77



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/



  7,359.52



/



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/



  339.84



/



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/  2/26/2026 10,728.18



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/  58.98



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/  5,304.74



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/  6.93



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

5,045.25 8-IOT



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

5.38 8-IOT



File Name



Translated Name



Type



MIME type



 iot2.0



.docx



Summary of IoT 2.0 Issues.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  IOT2.0



20250115



IoT 2.0 Rectification 20250115 .docx Iteration.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  IOT2.0



0330



application/vnd.openxmlformats-officedo .docx IoT 2.0 Debugging Tool 0330 Iteration.docx Word (.docx) cument.wordprocessingml.document



 iot2.0



IoT 2.0 Persistent Computation Payload .docx Packet Processing.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



IOT2..d0ocx1030



IoT 2.0 Debugging Tool 1030 Iteration (Cloud).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



    IOT-25 Q2 3 4



. IoT - Overall Requirements for Q2, Q3, and



application/vnd.openxmlformats-officedo



docx



Q4 Iterations in 2025.docx



Word (.docx) cument.wordprocessingml.document



.docx



Handover Documents.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



IOT2.0.docx



IoT 2.0 Binding Point Query Requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



iot2.0.docx



Summary of IoT 2.0 Improvement and User



application/vnd.openxmlformats-officedo



Experience Issues.docx



Word (.docx) cument.wordprocessingml.document



  IOT2.0



IoT 2.0 Debugging Tool Optimization - .docx Cloud.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 iot2.0



.xlsx



IoT 2.0 Requirements Collection.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 IoT debugging tools project issue



IOT



.xlsx follow-up.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

477.22 8-IOT



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

1,759.06 8-IOT



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

935.64 8-IOT



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

6.24 8-IOT



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

4,783.33 8-IOT



   /Original Folder/BDTP



/20-



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

2/26/2026 14,191.19 8-IOT



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

5.27 8-IOT



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

5.39 8-IOT



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

87.98 8-IOT



   /Original Folder/BDTP



/20-



2/26/2026



 /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

1,910.33 8-IOT



   /Original Folder/BDTP



/20-



2/26/2026



    /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



13.99 8-IOT /



&



&



   /Original Folder/BDTP



/20-



2/26/2026



    /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



19.89 8-IOT /



&



&



File Name



Translated Name



Type



MIME type



  IOT2.0



Q1-Q4



application/vnd.openxmlformats-officedo .xlsx IoT 2.0 Debugging Tools Q1-Q4 Plan.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



 iot2.0



.docx



iot2.0 template update.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 IOT2.0



application/vnd.openxmlformats-officedo .docx IoT 2.0 Monitoring Status Calculation.docx Word (.docx) cument.wordprocessingml.document



.xlsx



Zhibin's handover matters during his leave.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 Local encoding and local name .xmind delivery.xmind



  Revit



Calculation of cross-floor risers based on



20251119.docx



Revit model 20251119.docx



xmind



application/x-zip



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  L3 L3



L3 and non-L3 pipeline network hierarchical



application/vnd.openxmlformats-officedo



.docx demand framework.docx



Word (.docx) cument.wordprocessingml.document



.xmind .

xmind



Pipe type generation.xmind

Remove the distinction between conventional valves and terminal valves.xmind



.docx20251113



Calculation of risers spanning multiple floors 20251113 [Oblivion].docx



xmind



application/x-zip



xmind



application/x-zip



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xmind _.

xmind



Multi-floor riser pipe handling.xmind



xmind



Cancel the tags _water pipes, air ducts, gas



pipes.xmind



xmind



application/x-zip application/x-zip



.url



Untitled Mind Map.url



  /



text/x-url



  L3 L3 2.xmind L3.xlsx



L3 and non-L3 classification 2.xmind



xmind



application/x-zip



L3 Pipeline Classification Expected Work



application/vnd.openxmlformats-officedo



Content.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



   /Original Folder/BDTP



/20-



2/26/2026



    /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step



620.67 8-IOT /



&



&



   /Original Folder/BDTP



/20-



2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

79.93 8-IOT /



   /Original Folder/BDTP



/20-



2/26/2026

2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/Step

227.69 8-IOT /



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-WEB/  9,768.61



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 9.35



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 2,511.74



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 1,895.42



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 10.24



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 128.51



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 84.93



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 7.55



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 8.21



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 0.11



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



   258.91 /L3 L3



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



   43.63 /L3 L3



File Name

.docx



Translated Name Menu Function Changes.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



L3.xmind -.docx



L3 pipeline hierarchical issues.xmind

Pipeline Classification - Product and Back-end Overall Logic Adjustment Flowchart.docx



xmind



application/x-zip



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Supports configuring the model recognition



 range within a limited scope for each



   .url



project.



/



text/x-url



 Supports setting forward and reverse .xmind ranges in the project.xmind



xmind



application/x-zip



.xmind



Setting calculation boundaries for fluid piping networks.xmind



xmind



application/x-zip



.xlsx



Fluid Piping Network Types.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Automatic scheduling calculation.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.docx



application/vnd.openxmlformats-officedo Problem with cross-floor riser display.docx Word (.docx) cument.wordprocessingml.document



4.xmind



Calculation of risers across floors 4.xmind xmind



application/x-zip



 IoT Key Transformation Project



IOT



.xlsx Contents.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.docx



General Backend Services.docx



   20241030 IOT2.0   1030 .docx



(20241030) IoT 2.0 Debugging Tool 1030 Iteration.docx



   20241030 IOT2.0   1130 .docx



(Repeated 20241030) IoT 2.0 Debugging Tool 1130 Iteration.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



IOT2.0-.docx Q4.xlsx



IoT 2.0 Single Point Debugging - Edge Side.docx

Q4 stage calculations.xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



   226.52 /L3 L3



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



   8.05 /L3 L3



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



   2/26/2026 1,829.43 /L3 L3



2/26/2026



0.11 /Orig/ina/1l0F-oPlRdeDr//DBDTXT2P.0/DTX_v2.0//20-



2/26/2026



31.30 /Orig/ina/1l0F-oPlRdeDr//DBDTXT2P.0/DTX_v2.0//20-



2/26/2026



7.42 /Orig/ina/1l0F-oPlRdeDr//DBDTXT2P.0/DTX_v2.0//20-



2/26/2026



4.12 /Orig/ina/1l0F-oPlRdeDr//DBDTXT2P.0/DTX_v2.0//20-



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  5.05 /



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  2/26/2026 1,094.85 /



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



  303.47 /



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/IOT



 16.05



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/DTX-



 84.66



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 2/26/2026 7,987.54 -Web



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 2/26/2026 1,266.01 -Web



  /Original Folder/BDTP



/20-



  /10-PRD/DTX2.0/DTX_v2.0/



 2/26/2026 3,217.74 -Web



2/26/2026



  /Original Folder/BDTP



/20-



  28.87



/10-PRD/DTX2.0/



File Name



1.xmind



1028.xmind



.docx



 DTX2



.xlsx



DTX2-2024-Q4.pptx



 Q4



.xlsx



Translated Name



Type



MIME type



January presentation script outline.xmind xmind



application/x-zip



1028 Presentation Script Outline.xmind Optimization Items.docx DTX2 Arrival Demo.xlsx DTX2-2024-Q4.pptx Q4 Optimization Items.xlsx



xmind



application/x-zip



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  20231230 - .docx



20231230 Iteration - Pre-release.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 20240130 .docx



Iteration 20240130.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



_-_.docx



Deployment Documentation - Development



application/vnd.openxmlformats-officedo



Environment.docx



Word (.docx) cument.wordprocessingml.document



  _-_1206



. Deployment Documentation - 1206 (Test



docx



Environment).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



_-_.docx



Deployment Documentation - Test Environment.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  20231230 - .docx



20231230 Iteration - Production.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 OPS-



OPS Instantiation Results Interface [PRD].docx [PRD].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 ops-



[PRD].docx



ops-Artificial Complement Interface [PRD].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



   ops



25-Q2 Q3 .docx ops iterations [25-Q2, Q3].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Menu configuration items were iterated and



application/vnd.openxmlformats-officedo



8



.docx launched in early August.docx



Word (.docx) cument.wordprocessingml.document



 ops



.docx



OPS Function Introduction.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  ops



25-Q1 .docx



ops iteration [25-Q1].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Knowledge Base Required Additions -



-



.xlsx Confirmed Version.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  [ ][PRD]



v2.0.docx



application/vnd.openxmlformats-officedo [Recycled][PRD] Work Calendar v2.0.docx Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/20-



  12.43



/10-PRD/DTX2.0/



  /Original Folder/BDTP



/20-



  2/26/2026 4,330.56



/10-PRD/DTX2.0/



2/26/2026



  /Original Folder/BDTP



/20-



  4.50



/10-PRD/DTX2.0/



2/26/2026



  /Original Folder/BDTP



/20-



  10.30



/10-PRD/DTX2.0/



  /Original Folder/BDTP



/20-



  2/26/2026 2,672.15



/10-PRD/DTX2.0/



2/26/2026



  /Original Folder/BDTP



/20-



  17.22



/10-PRD/DTX2.0/



2/26/2026



5.17 /O/rigina/1l0F-oPlRdeDr//DBDTXT2P.0///20-



2/26/2026



4.72 /O/rigina/1l0F-oPlRdeDr//DBDTXT2P.0///20-



2/26/2026



6.14 /O/rigina/1l0F-oPlRdeDr//DBDTXT2P.0///20-



2/26/2026



5.09 /O/rigina/1l0F-oPlRdeDr//DBDTXT2P.0///20-



2/26/2026



6.18 /O/rigina/1l0F-oPlRdeDr//DBDTXT2P.0///20-



2/26/2026



5.18 /O/rigina/1l0F-oPlRdeDr//DBDTXT2P.0///20-



  /Original Folder/BDTP



   2/26/2026 9,411.27



/10-PRD/DTX2.0/



/20/OPS



  /Original Folder/BDTP



   2/26/2026 3,011.01



/10-PRD/DTX2.0/



/20/OPS



  /Original Folder/BDTP



   2/26/2026 4,564.44



/10-PRD/DTX2.0/



/20/OPS



  /Original Folder/BDTP



   2/26/2026 1,548.81



/10-PRD/DTX2.0/



/20/OPS



  /Original Folder/BDTP



   2/26/2026 6,062.51



/10-PRD/DTX2.0/



/20/OPS



  /Original Folder/BDTP



   2/26/2026 11,841.06



/10-PRD/DTX2.0/



/20/OPS



2/26/2026



  /Original Folder/BDTP



   48.75



/10-PRD/DTX2.0/



/20/



  /Original Folder/BDTP



   2/26/2026 1,103.38



/10-PRD/DTX2.0/



/20/



File Name



.docx



.xlsx



 [PRD]



v2.0.docx



[]



[PRD].docx

.



docx



Translated Name Work calendar supports writing result data.docx The knowledge base needs to be updated.xlsx

[PRD] Work Calendar v2.0.docx [Recycled] Work Calendar Tags and Dictionary Integration [PRD].docx Batch create time plans and goal plans.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



City Gas Price Survey.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



application/vnd.openxmlformats-officedo Carbon Emission Factor Data Service.docx Word (.docx) cument.wordprocessingml.document



.docx



Carbon Emission Responsibility Factor Data Service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



City Time-of-Use Electricity Price Data Service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Project-level electricity price data service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Electricity price and carbon emission factor



application/vnd.openxmlformats-officedo



.xlsx related codes.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



.docx



City Gas Price Inquiry Interface.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-2025.xlsx



Electricity Price Data - 2025.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



-2026.url



Electricity price data - 2026.url



  /



text/x-url



.url



Electricity price collection method.url



  /



text/x-url



-202601.pdf



Fujian-202601.pdf



 PDF



application/pdf



-202601.png



Guangzhou-202601.png



 (PNG) image/png



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



   5.57



/10-PRD/DTX2.0/



/20/



2/26/2026



  /Original Folder/BDTP



   63.30



/10-PRD/DTX2.0/



/20/



  /Original Folder/BDTP



   2/26/2026 6,554.00



/10-PRD/DTX2.0/



/20/



2/26/2026



  /Original Folder/BDTP



   7.79



/10-PRD/DTX2.0/



/20/



2/26/2026



  /Original Folder/BDTP



   5.86



/10-PRD/DTX2.0/



/20/



  /Original Folder/BDTP    /10-PRD/DTX2.0/  2/26/2026 9,083.65



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  115.10



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  6.72



/20/



  /Original Folder/BDTP    /10-PRD/DTX2.0/  2/26/2026 1,612.17



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  7.87



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  14.29



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  5.64



/20/



2/26/2026



40.48 /Orig/ina/1l0F-oPlRdeDr//DBDTXT2P.0///20-



2/26/2026



0.11 /Orig/ina/1l0F-oPlRdeDr//DBDTXT2P.0///20-



2/26/2026



0.11 /Orig/ina/1l0F-oPlRdeDr//DBDTXT2P.0///20-



2/26/2026



193.47 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202601//20-



2/26/2026



457.20 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202601//20-



File Name



Translated Name



Type



MIME type



-202601.pdf



Jiangsu-202601.pdf



 PDF



application/pdf



-202601.pdf



Shenzhen-202601.pdf



 PDF



application/pdf



-202601.png



Hubei-202601.png



 (PNG) image/png



-202601.pdf



Shanghai-202601.pdf



 PDF



application/pdf



-202601.pdf



Beijing-202601.pdf



 PDF



application/pdf



-202602.pdf



Shanghai-202602.pdf



 PDF



application/pdf



-202602.png



Hubei-202602.png



 (PNG) image/png



-202602.pdf



Beijing-202602.pdf



 PDF



application/pdf



-202602.pdf



Fujian-202602.pdf



 PDF



application/pdf



-202602.pdf



Jiangsu-202602.pdf



 PDF



application/pdf



-202602.jpg



Guangzhou-202602.jpg



 (JPEG) image/jpeg



-202602.pdf



Shenzhen-202602.pdf



 PDF



application/pdf



 [PRD]



V2.0.docx



[PRD] Complement Logic V2.0.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 .docx



Statistical calculations and queries for persistent abnormal data.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Statistical Indicator Calculation Logic for Derivative Data [Deprecated].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



V2.0

-20230228.docx



Persistence Rules V2.0 Feature Changes -



application/vnd.openxmlformats-officedo



20230228.docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



271.42 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202601//20-



2/26/2026



121.80 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202601//20-



2/26/2026



904.07 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202601//20-



2/26/2026



169.76 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202601//20-



2/26/2026



172.31 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202601//20-



2/26/2026



168.91 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202602//20-



2/26/2026



901.83 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202602//20-



2/26/2026



172.34 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202602//20-



2/26/2026



192.20 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202602//20-



2/26/2026



271.67 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202602//20-



  /Original Folder/BDTP



/20-



   /10-PRD/DTX2.0/



/



   2/26/2026 7,663.23 /



/



/202602



2/26/2026



121.66 /Orig/ina/1l0F-oPlRdeDr//DB/DTXT2P.0//202602//20-



  /Original Folder/BDTP    /10-PRD/DTX2.0/  2/26/2026 3,921.59



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  630.67



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  7.05



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  115.13



/20/



File Name



Translated Name



Type



MIME type



. Persistent data data types support various



application/vnd.openxmlformats-officedo



xlsx



dimensions.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



 .docx



The query object contains information points with manually observed data.docx



   [PRD]x    -accd accm



1y .docx



[PRD]x Applications - Data Analysis Persistent Queries - ACCD and ACCM Support 1y Precision.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  -



. Standard Product - Rules for Persistent



docx



Calculation of Switched Variables.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Query persistent data and correct .docx precision.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 [PRD]accmint



application/vnd.openxmlformats-officedo .docx [PRD]accmint Persistence Calculation.docx Word (.docx) cument.wordprocessingml.document



  Persistence - Logic for Processing



-



. Statistical Indicators Across



docx



Dimensions.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Counting the number of objects based on information point enumeration values



[PRD].docx



[PRD].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Query persistence rules after instantiation.docx



 [PRD] .docx



[PRD] Calculation of Persistent Data Current Statistics.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Statistics on the duration of device status



application/vnd.openxmlformats-officedo



.docx within a day.docx



Word (.docx) cument.wordprocessingml.document



 Manually collected data writing and .docx querying.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  X -



X Application - Edge-Side Aggregation .docx Interface Design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



X-.docx .

docx

.

docx



X Application - Cloud Aggregation Interface



application/vnd.openxmlformats-officedo



Design.docx



Word (.docx) cument.wordprocessingml.document



Multi-project data query and aggregation interface requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Based on information points, batch statistical analysis of device data.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  32.19



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  5.12



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  387.48



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  454.94



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  534.40



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  839.00



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  121.76



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  87.58



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  151.10



/20/



  /Original Folder/BDTP    /10-PRD/DTX2.0/  2/26/2026 2,621.94



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  347.45



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX2.0/  7.66



/20/



  /Original Folder/BDTP    /10-PRD/DTX2.0/  2/26/2026 1,277.61



/20-



/



/



  /Original Folder/BDTP    /10-PRD/DTX2.0/  2/26/2026 2,255.68



/20-



/



/



2/26/2026



9.40 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



2/26/2026



8.30 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



File Name



Translated Name



Type



MIME type



X-.docx



application/vnd.openxmlformats-officedo X Data Quality - Aggregation Interface.docx Word (.docx) cument.wordprocessingml.document



bdtp.

docx

.docx .docx



Required information points for asset groups calculated by bdtp.docx

Supports the maintenance of information such as responsible persons and departments for equipment and spaces.docx

Asset Ledger Aggregation Interface (Third Batch) "Includes links to the first two batches of documents".docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  MEOS



rwd



MEOS work order group rwd aggregation



application/vnd.openxmlformats-officedo



.docx interface.docx



Word (.docx) cument.wordprocessingml.document



-.docx



Second-hand development - Group data aggregation interface.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



application/vnd.openxmlformats-officedo Device Instance Tree Query Interface.docx Word (.docx) cument.wordprocessingml.document



.docx .

docx



Risk Group Aggregation Interface.docx

Filter space function type tree based on examples.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-.docx



Release Log - Data Service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 .docx



[Deprecated Requirement] Support for



application/vnd.openxmlformats-officedo



writing physical world data to the north.docx Word (.docx) cument.wordprocessingml.document



  Relationship & Routing Interface Upgrade



application/vnd.openxmlformats-officedo



&



[PRD].docx [PRD].docx



Word (.docx) cument.wordprocessingml.document



.docx



Query the public pipes in the blocked water



application/vnd.openxmlformats-officedo



space.docx



Word (.docx) cument.wordprocessingml.document



.docx



Path Query Communication Consensus.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx



The image library needs to add supported



application/vnd.openxmlformats-officedo



information points. (xlsx)



Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



  /Original Folder/BDTP    /10-PRD/DTX2.0/  2/26/2026 1,639.55



/20-



/



/



  /Original Folder/BDTP    /10-PRD/DTX2.0/  2/26/2026 1,357.52



/20-



/



/



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



2,409.96 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/ 1,095.61 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/ 7,244.59 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/ 258.47 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/ 1,036.49 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/ 335.00 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/ 2,104.96 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/ 503.13 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/ 1,761.72 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/ 972.77 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/ 357.20 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/ 1,519.04 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/

4.98 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



File Name



[PRD].docx



Translated Name



Type



MIME type



Tag-based route query scenario extension



application/vnd.openxmlformats-officedo



[PRD].docx



Word (.docx) cument.wordprocessingml.document



.xlsx



Route lookup whitelist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



   [ ] 3DMax .docx



application/vnd.openxmlformats-officedo [Deprecated] Query 3DMax Models.docx Word (.docx) cument.wordprocessingml.document



 3d-object



.docx



].docx [PRD][



3d-object data interface.docx

Load Tree Query [PRD][Convert to Information Point Calculation].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 20240715-



.docx



20240715-Northbound Interface Requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Equipment Positioning Code Adjustment .docx Processing Scheme.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



[PRD].docx



Geometric Data Query [PRD].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-.xlsx



application/vnd.openxmlformats-officedo Interface List - for Encyclopedia Display.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



.docx



Find the number of controllable objects.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Querying objects based on twin values of



application/vnd.openxmlformats-officedo



.docx information points.docx



Word (.docx) cument.wordprocessingml.document



-.xlsx



application/vnd.openxmlformats-officedo Device Location - New and Old Data.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



-

24.12.31.xlsx



List of required interfaces for northbound traffic - as of 24.12.31.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



-

24.12.31.xlsx



Full list of data service interfaces - as of 24.12.31.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 2.x .docx



202408 -



(This document is no longer updated due to



the topic's expansion on 202408) Business



2.x Planning Delivery Standards -



application/vnd.openxmlformats-officedo



Understanding and Analysis.docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



13.48 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



2/26/2026



23.75 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



2/26/2026



66.71 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



2/26/2026



189.99 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



  /Original Folder/BDTP    /10-PRD/DTX2.0/  2/26/2026 1,491.23



/20-



/



/



2/26/2026



543.40 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



2/26/2026



5.47 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



  /Original Folder/BDTP    /10-PRD/DTX2.0/  2/26/2026 1,588.71



/20-



/



/



2/26/2026



119.95 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



2/26/2026



5.55 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



2/26/2026



652.08 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



2/26/2026



85.85 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



2/26/2026



22.75 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



2/26/2026



70.45 /Origina/1l0F-oPlRdeDr//DBDTXT2P.0///20-/



2/26/2026



  /Original Folder/BDTP



/20-



  14.56



/10-PRD/DTX2.0/



File Name

DTX2.02.x_0ls2x410



Translated Name

(Dated 202410, no longer updating) DTX2.0_Function Verification Data Preparation and Content Production.xlsx



Type



MIME type



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 Overview of Dirty Data Generated by .xlsx Configuration Table Changes.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Upload offline configuration table.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.docx DTX1.d.0ocx



Equipment installation height and specification requirements.docx

(DTX1.0) provides the ability to delete buildings and floors.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx .docx



Implementation of a panoramic view of business scenarios.docx

Product Interface Framework and Function Menu Overview (Discontinued).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



`DTX'`.doc'x _



'DTX' Requirements for 'Operations and



Maintenance Platform' Menu Functions and



application/vnd.openxmlformats-officedo



Permissions.docx



Word (.docx) cument.wordprocessingml.document



 RW5_Revit



.docx



RW6._dRocexvit



 RW3_RW3-1_RW3-2.Revit .docx



RW5_Revit Modeling Tool Plugin.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



RW6_Revit Family Library Files and Family



application/vnd.openxmlformats-officedo



Library Inventory Update.docx



Word (.docx) cument.wordprocessingml.document



RW3_RW3-1_RW3-2.Revit Window Program.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 RW4.



A.docx



.docx



 W1_W2_RW1_RW2_A1_A2. .docx



RW4. Production Tools A.docx

Impact Analysis and Handling Measures After Configuration Table Upgrade.docx

W1_W2_RW1_RW2_A1_A2.Login and Project Selection.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



coding.docx



Coding Problem Submission Requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 .docx



Methods for interpreting and classifying commonly used business objects using data dictionary definitions.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



CAD.docx .

xmind

BOSSDTX

20230320.xlsx



Attachment: Basic Principles of Local Name, Local Code, Digital Delivery Name, and CAD Drawing Code in Product Design.docx

Family library and family library inventory storage and retrieval.xmind

BOSS and DTX interface information 20230320.xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

 application/x-zip

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx DTXBO.dSoScx 202311



External System Integration Requirements List.xlsx

DTX Integration with BOSS Requirements (November 2023 Iteration Cancelled).docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/20-



  171.61



/10-PRD/DTX2.0/



2/26/2026



  /Original Folder/BDTP



/20-



 3.06



/10-PRD/DTX1.0



2/26/2026



  /Original Folder/BDTP



/20-



 5.47



/10-PRD/DTX1.0



  /Original Folder/BDTP



/20-



 2/26/2026 4,203.52



/10-PRD/DTX1.0



  /Original Folder/BDTP



/20-



 2/26/2026 14,764.90



/10-PRD/DTX1.0



  /Original Folder/BDTP



/20-



 2/26/2026 4,234.02



/10-PRD/DTX1.0



  /Original Folder/BDTP



/20-



 2/26/2026 3,001.27



/10-PRD/DTX1.0



2/26/2026



  /Original Folder/BDTP



/20-



 893.32



/10-PRD/DTX1.0



  /Original Folder/BDTP



/20-



 2/26/2026 2,844.61



/10-PRD/DTX1.0/02-Revit



2/26/2026



  /Original Folder/BDTP



/20-



 118.31



/10-PRD/DTX1.0/02-Revit



  /Original Folder/BDTP



/20-



 2/26/2026 13,660.74



/10-PRD/DTX1.0/02-Revit



  /Original Folder/BDTP



/20-



 2/26/2026 10,588.67



/10-PRD/DTX1.0/02-Revit



  /Original Folder/BDTP



/20-



  2/26/2026 43,167.27



/10-PRD/DTX1.0/00-



2/26/2026



  /Original Folder/BDTP



/20-



  684.50



/10-PRD/DTX1.0/00-



2/26/2026



  /Original Folder/BDTP



/20-



  4.84



/10-PRD/DTX1.0/00-



  /Original Folder/BDTP



/20-



  2/26/2026 1,268.67



/10-PRD/DTX1.0/00-



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



  /Original Folder/BDTP



/20-



  7.43



/10-PRD/DTX1.0/00-



  /Original Folder/BDTP



/20-



  7.53



/10-PRD/DTX1.0/00-



  /Original Folder/BDTP



/20-



  224.30



/10-PRD/DTX1.0/06-Boss



  /Original Folder/BDTP



/20-



  9.40



/10-PRD/DTX1.0/06-Boss



  /Original Folder/BDTP



/20-



  371.24



/10-PRD/DTX1.0/06-Boss



File Name



Translated Name



 A7-4.



. A7-4. Dynamic Display of Problem



docx



Numbers and Information Items.docx



A7..docx



A7. Spatial Model Verification.docx



 A3-1.



A3-1. Model Display and Toolbar .docx Upgrade.docx



A11-1.App.



docx



A11-1. Offline Data Upgrade (App).docx



 A12.App



.docx



A4_A7A_App9..docx



A12. Minor App Optimizations.docx

A4_A7_A9. Model Problem Recording and Display Logic (App).docx



 A3.



.docx



A3. Main Interface.docx



 A10-1.



.docx



A10-1. Piping Relationships.docx



  A11.



App .docx



A1.0d-o3c.x



A11. Offline Data (App).docx

A10-3. Attachment: Explanation of Business Relationship Configuration Table.docx



 A9-2.



.docx



A9-2. Pipes and Fittings.docx



A16..docx A10-4.v2.x.

docx



A16. Manual Delivery of Fluid Piping Network Information.docx

A10-4. Power Supply and Distribution Relationship Delivery v2.x Upgrade.docx



 A10-2.



.docx



A9..docx A6..docx CADApp



A7-3..docx



A10-2. Line Relationships.docx

A9. Mechanical and Electrical Inspection (General).docx

A6. [Development Suspended] CAD Verification (App).docx

A7-3. Installation Management QR Code.docx



 A10-3.



.docx



A10-3. Other Relationships.docx



 A14.



.docx



 A9-1.



.docx



A14. On-site Inspection.docx

A9-1. Mechanical and Electrical Equipment.docx



 A15.



.docx



A15. Relational Attributes.docx



 A7-1.



.docx



A7-1. Marking Issues.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/20-



 2/26/2026 3,051.43



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 10,595.69



/10-PRD/DTX1.0/03-App



2/26/2026



  /Original Folder/BDTP



/20-



 358.82



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 2,451.50



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 7,903.64



/10-PRD/DTX1.0/03-App



2/26/2026



  /Original Folder/BDTP



/20-



 252.14



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 2,832.28



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 1,336.20



/10-PRD/DTX1.0/03-App



2/26/2026



  /Original Folder/BDTP



/20-



 256.18



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 2,217.42



/10-PRD/DTX1.0/03-App



2/26/2026



  /Original Folder/BDTP



/20-



 345.80



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 3,604.58



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 2,927.57



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 1,096.22



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 2,335.26



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 1,118.85



/10-PRD/DTX1.0/03-App



2/26/2026



  /Original Folder/BDTP



/20-



 481.24



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 6,556.05



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 3,675.11



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 20,823.93



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 1,051.16



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 3,024.74



/10-PRD/DTX1.0/03-App



File Name



Translated Name



Type



MIME type



 A13.App



.docx



A13.App On-site Inspection.docx



 A7-2. .docx



A7-2. Delivered Building Structure and Property Zoning.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



S4._.docx S10........BdooscsxMQ



S4. Relationship Calculation Instructions.docx

S10. Interface with external systems (BossMQ, Yiheng, DingTalk, ...).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 S6.



B.docx



S6. Production Tools B.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



S4-2..docx



S4-2. Multi-stage computation of relations.docx



 S4-1.



. S4-1. Automatic Calculation of Equipment



docx



Service Space Relationships.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BOSS DTX



.xlsx



S8..



docx



BOSS and DTX interface information.xlsx

S8. Automatic Calculation of Object Instance Information Point Values.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  S1.BOSS DTX



.docx



S1.BOSS and DTX Interface.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  S9-1.



-



S9-1. Data Services - Pipeline Group .docx Related.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 S11.



.docx



S11. Acceptance Results.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



S7..docx



S7.Backend Configuration Table.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



S..docx



S. Backend Service Business Configuration



application/vnd.openxmlformats-officedo



Summary Table (Deprecated).docx



Word (.docx) cument.wordprocessingml.document



   _



Copy_ Spatial and Mechanical &



   _20220811 . Electrical Inspection Issues Summary



application/vnd.openxmlformats-officedo



xlsx



_Updated 20220811.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



X.docx



Information records configured on the X platform.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 S4-3.



S4-3. Relationship Calculation .docx Configuration Table Upgrade.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



20220413.zip



Admin Configuration Table 20220413.zip



W100_.docx



W100_Yue Zhibin Demand Pool.docx



  W13-5.



Boss .docx



W13-5. Send the report to the Boss (path planning, initialization).docx



 (.zip) application/x-zip-compressed

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W13-2.



W13-2. Generating Project Closing Meeting



application/vnd.openxmlformats-officedo



.docx Materials.docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/20-



 2/26/2026 13,002.71



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



 2/26/2026 7,998.50



/10-PRD/DTX1.0/03-App



  /Original Folder/BDTP



/20-



  2/26/2026 10,418.68



/10-PRD/DTX1.0/04-



2/26/2026



  /Original Folder/BDTP



/20-



  156.20



/10-PRD/DTX1.0/04-



2/26/2026



  /Original Folder/BDTP



/20-



  234.79



/10-PRD/DTX1.0/04-



2/26/2026



  /Original Folder/BDTP



/20-



  5.08



/10-PRD/DTX1.0/04-



  /Original Folder/BDTP



/20-



  2/26/2026 2,205.43



/10-PRD/DTX1.0/04-



2/26/2026



  /Original Folder/BDTP



/20-



  24.97



/10-PRD/DTX1.0/04-



  /Original Folder/BDTP



/20-



  2/26/2026 1,835.30



/10-PRD/DTX1.0/04-



2/26/2026



  /Original Folder/BDTP



/20-



  231.13



/10-PRD/DTX1.0/04-



  /Original Folder/BDTP



/20-



  2/26/2026 1,051.78



/10-PRD/DTX1.0/04-



2/26/2026



  /Original Folder/BDTP



/20-



  7.04



/10-PRD/DTX1.0/04-



  /Original Folder/BDTP



/20-



  2/26/2026 16,337.32



/10-PRD/DTX1.0/04-



  /Original Folder/BDTP



/20-



  2/26/2026 1,049.94



/10-PRD/DTX1.0/04-



2/26/2026



  /Original Folder/BDTP



/20-



  612.68



/10-PRD/DTX1.0/04-



2/26/2026



  /Original Folder/BDTP



/20-



  5.11



/10-PRD/DTX1.0/04-



  /Original Folder/BDTP



/20-



  2/26/2026 2,767.77



/10-PRD/DTX1.0/04-



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/04-



 2/26/2026 25,065.52 /20220413



  /Original Folder/BDTP



/20-



 2/26/2026 7,399.39



/10-PRD/DTX1.0/01-WEB



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



 416.69



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



 2/26/2026 2,688.79



File Name



Translated Name



Type



MIME type



 W13-4.



W13-4. Project Phase Reporting .docx Materials.docx



 W13-3. .docx



W13-3. Implementation Plan for Building Digital Twin Services.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W13-1.



W13-1. Generating Project Kick-off Meeting



application/vnd.openxmlformats-officedo



.docx Materials.docx



Word (.docx) cument.wordprocessingml.document



  Startup optimization (after delivery scope



application/vnd.openxmlformats-officedo



(



).pptx modification).pptx



PPT (.pptx) cument.presentationml.presentation



(3).pptx



On-site survey service implementation plan



application/vnd.openxmlformats-officedo



(3).pptx



PPT (.pptx) cument.presentationml.presentation



3.pptx



application/vnd.openxmlformats-officedo 3. Information Delivery Phase Report.pptx PPT (.pptx) cument.presentationml.presentation



1.pptx



1. Civil Engineering Space Delivery Phase



application/vnd.openxmlformats-officedo



Report.pptx



PPT (.pptx) cument.presentationml.presentation



4.pptx 2.

pptx

.xlsxPPT



4. Relationship Delivery Phase.pptx

2. Delivery Phase Report of Mechanical and Electrical Equipment and Piping.pptx

Data Sources and Algorithms for Fields in Periodic Report PPTs.xlsx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.pptx



Project completion.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



.xlsx



Project Completion Report Field Description.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



W20-2..docx



W20-2. Generating QR Code Encoding.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  W20-Z0. IOT .docx



W20-Z0. Standard IoT Delivery.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  W20-1.IOT



_



W20-1.IoT Collaboration Form - To be filled



application/vnd.openxmlformats-officedo



.docx out by the administrator.docx



Word (.docx) cument.wordprocessingml.document



 W20-5.IOT .docx



W20-5.IoT Operation and Maintenance Work Order (Digital Twin Operation and Maintenance).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



 2/26/2026 1,802.80



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



 2/26/2026 2,490.79



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



 2/26/2026 5,279.87



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



  2/26/2026 8,241.03 /



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



  2/26/2026 13,791.85 /



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



  111.28 /



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



  54.83 /



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



  120.31 /



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



  171.09 /



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



  969.74 /



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



  2/26/2026 20,367.42 /



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W13_



  2/26/2026 2,303.63 /



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



 2/26/2026 4,332.89



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



 2/26/2026 21,848.10



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



 2/26/2026 1,963.79



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



 2/26/2026 2,906.88



File Name



Translated Name



Type



MIME type



IOT1.0.docx



IoT 1.0 Binding Point Query Requirements.docx



 W20-4.IOT_-_



. W20-4.IOT_-_Connection Gateway



docx



[Deprecated].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Offline alarm optimization.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 IOT1.0



.docx



IoT 1.0 Template Update.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W20-4.IOT_-_



.docx



W20-4.IOT_-_Connection Gateway.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Edge-side online state derivation optimization.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx iot1.0

0330.docx



Engineering Business Collaboration Table



application/vnd.openxmlformats-officedo



Import Template.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



iot1.0 Online Status Derivation Logic Optimization 0330.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 IOT_-_



IoT--Interface System Requirements .xmind Analysis.xmind



 W20-3.IOT_-_



. W20-3.IOT--Dating System



docx



[Deprecated].docx



xmind



application/x-zip



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 IOT_-_



.xlsx IoT Integration System Workflow.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 W20-3.IOT_-_



.docx



application/vnd.openxmlformats-officedo W20-3.IOT--Interconnection System.docx Word (.docx) cument.wordprocessingml.document



 IOT1.0



IoT 1.0 Protocol-Based Pointer .docx Requirement Statistics.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W10.



. W10 System Diagram Template Tool



docx



[Suspended].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W14-1..

docx



W14-1. Based on the survey questionnaire



application/vnd.openxmlformats-officedo



delivery system.docx



Word (.docx) cument.wordprocessingml.document



 ShowCase



.docx ShowCase Product Issue Log.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  5.38 /W20-4.IOT_-_



2/26/2026



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  1,611.25 /W20-4.IOT_-_



2/26/2026



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  5.20 /W20-4.IOT_-_



2/26/2026



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  395.12 /W20-4.IOT_-_



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  2/26/2026 5,750.05 /W20-4.IOT_-_



2/26/2026



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  5.70 /W20-4.IOT_-_



2/26/2026



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  12.41 /W20-4.IOT_-_



2/26/2026



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  6.34 /W20-4.IOT_-_



2/26/2026



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  302.94 /W20-3.IOT_-_



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  2/26/2026 2,931.96 /W20-3.IOT_-_



2/26/2026



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  8.92 /W20-3.IOT_-_



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  2/26/2026 2,933.73 /W20-3.IOT_-_



2/26/2026



  /Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W20_IOT



  5.26 /W20-3.IOT_-_



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W10_



 2/26/2026 4,553.27



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W14._



 2/26/2026 1,637.76



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W14._



 2/26/2026 1,096.96



File Name



Translated Name



Type



MIME type



.xlsx



Problem Association Table.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  W11-4.



application/vnd.openxmlformats-officedo BDTP .docx W11-4. Relationship Queries [BDTP].docx Word (.docx) cument.wordprocessingml.document



W11-2..docx



application/vnd.openxmlformats-officedo W11-2. Manual Delivery Relationships.docx Word (.docx) cument.wordprocessingml.document



W11-1..docx



W11-1. Automatic Relationship Calculation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W11-3..docx



W11-3. Calculating Relationship Information



application/vnd.openxmlformats-officedo



Points.docx



Word (.docx) cument.wordprocessingml.document



W12-2..docx



W12-2. Survey Questionnaire and Interview.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W12-1..docx



application/vnd.openxmlformats-officedo W12-1. Planning and Research Path.docx Word (.docx) cument.wordprocessingml.document



  W12-6.



23-530 . W12-6. Route Planning Service Upgrade



docx



(23-530).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W12-5.--.

docx



W12-5. Building - Main Functional Areas -



application/vnd.openxmlformats-officedo



Floors.docx



Word (.docx) cument.wordprocessingml.document



W12-4..docx



W12-4. Survey Results List.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Untitled.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W12-3..docx



  W30-2._ DTX-Web



   BDTP _ _



.docx



W12-3. Archived Project Materials.docx

W30-2._DTX-Web Physics is divided into BDTP version_ and_Asset Management version_.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W30-1._ .docx



W30-1._Computational Class, Add Tracking



application/vnd.openxmlformats-officedo



Points and Server Busy Notification.docx Word (.docx) cument.wordprocessingml.document



 W30-2._DTX-UX



W30-2._DTX-UX Design .docx Reconstruction.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-UX.xlsx



DTX-UX Redesign Priorities.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W14._



 33.85



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W11_



 2/26/2026 1,232.89



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W11_



 2/26/2026 15,636.02



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W11_



 2/26/2026 10,509.33



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W11_



 2/26/2026 3,401.15



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W12_



 891.65



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W12_



 2/26/2026 3,452.23



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W12_



 2/26/2026 8,625.90



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W12_



 2/26/2026 3,783.92



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W12_



 2/26/2026 5,505.61



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W12_



 923.54



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W12_



 2/26/2026 5,000.92



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W30_



 371.09



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W30_



 186.84



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W30_



  5.73 /DTX-UX



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W30_



  9.04 /DTX-UX



File Name



Translated Name



Type



MIME type



W3._.docx



W3._Main Interface Framework.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W4-6..docx



W4-6. Synchronization Data Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W4-1.



.docx



W4-1. Project Plan.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W4-2.



.docx



W4-2. Project Revenue Collection.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W4-14..docx



W4-14. Main Functional Area Completion.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W4-10..docx



W4-10. Deliverables Statistics.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W4-12..docx



W4-12. Phase Data Release.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W4-3..docx



W4-3. Project Outcome Statistics.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W4-11.



.docx



W4-11.Persistence Rules.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W4-13..docx



W4-13. Initiating Initial Delivery.docx



. Fluid Pipeline Network Verification Rules



xlsx



[Qipeng Maintenance].xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 W4-7.



.docx



W4-7. Data Validation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



   - -



Relationship-Device-Information Point .xlsx Class Rule Table.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



-.xlsx



application/vnd.openxmlformats-officedo Relationship-Device Class Rule Table.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Spatial Class Rule Table.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



-.xlsx



Device-Information Point Class Rule Table.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W3_



 10.87



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



 2/26/2026 1,253.22



  2/26/2026



/Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W4_



4,711.47



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



 2/26/2026 4,022.74



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



 2/26/2026 1,146.46



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



 2/26/2026 1,713.40



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



 2/26/2026 2,397.59



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



 2/26/2026 7,726.25



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



 539.35



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



 2/26/2026 1,325.15



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



  15.34



/W4-7_



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



  2/26/2026 15,840.84



/W4-7_



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   16.62



/W4-7_



/



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   321.02



/W4-7_



/



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   19.43



/W4-7_



/



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   16.02



/W4-7_



/



File Name



.xlsx



 W4-9-3.



.docx



 W4-9-2.



.docx



.xlsx



Translated Name



Type



MIME type



Information Point Class Rule Table.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



W4-9-3. Acceptance Results.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W4-9-2. Acceptance Sampling.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Project Completion Acceptance Sampling



application/vnd.openxmlformats-officedo



Rules Table.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Sampling Rules for Acceptance of



application/vnd.openxmlformats-officedo



Mechanical and Electrical Equipment.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



 Object Information Point Acceptance .xlsx Sampling Rule Table.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Relationship Acceptance Sampling Rules



application/vnd.openxmlformats-officedo



Table.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Sampling Rules Table for Acceptance of Civil Engineering Space.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



W4-9-1..docx



W4-9-1. Phased Acceptance Sampling.docx



 W4-8Revit .xlsx



W4-8 Revit Model Upload Log Download Template Table.xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 W4-8.Revit



.docx W4-8.Revit Model Upload Log.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W50-2. SZIFC.docx



W50-2. Export SZIFC.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W50-4.1



W50-4.1 Relationship Instance Import .xlsx Template.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



W50-4..docx



W50-4. Importing Relationship Examples.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   2/26/2026 1,890.07



/W4-7_



/



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



  2/26/2026 1,500.26



/W4-9_



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   2/26/2026 4,155.43



/W4-9_



/W4-9-2_



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   30.52



/W4-9_



/W4-9-2_



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   /W4-9_



/W4-9-1_



 18.87



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   /W4-9_



/W4-9-1_



 21.54



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   /W4-9_



/W4-9-1_



 8.22



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   /W4-9_



/W4-9-1_



 7.70



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



   /W4-9_



/W4-9-1_



 5,574.02



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



  8.95



/W4-8_Revit



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W4_



  663.30



/W4-8_Revit



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W50_



 2/26/2026 1,167.76



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W50_



 9.16



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W50_



 809.78



File Name



Translated Name



Type



MIME type



 W50-3.1



W50-3.1 Object Instance Import .xlsx Template.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 W50-1. SKU.docx W8._.docxBDTPDTX



W50-1. SKU Configuration.docx

W8. Differences in DTX usage between Group Business and BDTP.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W6-3..docx



 W6-1.CAD .docx



Web



  W6-2._Revit



Web .



docx



W6-3. Reverse Pipeline Generation.docx W6-1.CAD Drawing Verification Management [Web].docx

W6-2. Revit Model Issues [Web].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W60-1.



W60-1. Online FAQ for Auxiliary FAQ.docx Systems.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W60-2..docx



W60-2. Auxiliary Systems Knowledge Base.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W5-10.



.docx



W5-10. Equipment Group.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W5-9..docx



W5-9. Digital Delivery Name.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W5-6._ .docx



W5-6._Relationships.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W5-7.



.docx



W5-7 Main Function Areas.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W5..docx



W5 Information Entry Tool.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W5-15..docx



application/vnd.openxmlformats-officedo W5-15.Automatic Generation System.docx Word (.docx) cument.wordprocessingml.document



 W5-11.



.docx



application/vnd.openxmlformats-officedo W5-11. Information Point Calculation.docx Word (.docx) cument.wordprocessingml.document



 W5-12.O2O



.docx



W5-12.O2O Names and Codes.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W50_



 8.32



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W50_



 2/26/2026 5,669.20



  /Original Folder/BDTP



/20-



  2/26/2026 6,074.28



/10-PRD/DTX1.0/01-WEB/W8_



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W6_



 2/26/2026 1,070.48



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W6_



 146.84



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W6_



 2/26/2026 7,486.04



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W60_



 873.52



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W60_



 2/26/2026 1,730.44



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



 2/26/2026 33,082.88



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



 2/26/2026 4,222.90



  2/26/2026



/Original Folder/BDTP



/20-



/10-PRD/DTX1.0/01-WEB/W5_



1,311.32



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



 528.85



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



 2/26/2026 3,407.28



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



 2/26/2026 4,247.38



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



 2/26/2026 2,270.84



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



 2/26/2026 5,810.33



File Name



Translated Name



Type



MIME type



 W5-5. .docx W5-13..

docx



W5-5 System.docx

W5-13. Automatic Calculation System [Deprecated].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W5-1.



.docx



W5-1.Project Information.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W5-4.1.xlsx



W5-4.1 Device Import Template.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 W5-4. .docx



W5-4. Equipment.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W5-8._ .docx



W5-8._Vertical Shaft.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



W5-8.1.xlsx



W5-8.1 Shaft Import Template.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 W5-3._



.docx



W5-3._Business Space.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W5-3.1



.xlsx



W5-3.1 Property Zoning Import Template.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



W9-2..docx



application/vnd.openxmlformats-officedo W9-2. Model-less Location Diagram.docx Word (.docx) cument.wordprocessingml.document



 W9-1.2_



W9-1.2_System Diagram Editor Phase .docx II.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W9-1.1_



W9-1.1_System Diagram Editor Phase .docx 1.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W9-1.4_



W9-1.4_System Diagram Editor Phase .docx 4.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 W9-1.3_



W9-1.3_System Diagram Editor Phase .docx III.docx



 ZY-A01.



.docx



ZY-A01. On-site verification.docx



 ZY-A00. .docx



ZY-A00. Dependency Initialization Functionality for Initial Operation and Maintenance.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



 2/26/2026 1,682.80



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



 2/26/2026 20,603.74



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



 2/26/2026 2,609.78



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



  37.72



/W5-4



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



  2/26/2026 5,172.26



/W5-4



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



  2/26/2026 7,042.42



/W5-8



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



  32.86



/W5-8



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



  2/26/2026 2,723.84



/W5-3



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W5_



  72.60



/W5-3



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W9_



 2/26/2026 9,981.40



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W9_



  506.42 /W9-1



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W9_



  284.38 /W9-1



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W9_



  544.28 /W9-1



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/01-WEB/W9_



  5.66 /W9-1



  /Original Folder/BDTP



  2/26/2026 3,763.95



/10-PRD/DTX1.0/20-



/20/App



2/26/2026



  /Original Folder/BDTP



  5.59



/10-PRD/DTX1.0/20-



/20/App



File Name



Translated Name



 ZY-S01   202311



ZY-S01 maintenance services involve



BOSS BOSS integration requirements (cancelled



.docx



in November 2023).docx



 ZY-W00. .docx



ZY-W00. Dependency Initialization Functionality for Initial Operation and Maintenance.docx



 ZY-W02. .docx



ZY-W02. Initialize Transfer Maintenance, Verify Tasks and Issues.docx



 ZY-W04.



.docx



ZY-W04. Data Processing Before Release.docx



 ZY-W01.



.docx



ZY-W01. Operation and Maintenance Data Release.docx



 ZY-W03.



.docx



ZY-W03. Modify Business Implementation Time and Query Daily Operation and Maintenance Change Records.docx



DTX.docx RCC.docx RevitWeb.docx todoApp.

docx

_#2985.docx .docx



[Requirements] DTX Task System.docx

[Temporary Solution] Check how well the delivery data supports RCC risk events. (docx)

[Requirement] (Suspended) Web-based model operation interaction and Revit operation adaptation.docx

[Requirement] (todo) App Auto-Update.docx

[Requirement #2985] Standardized Regulations for Installation Methods and Dimensional Specifications.docx

[Market Research and Selection] External Cameras Supporting Secondary Development.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



     _Ws-1 Web .docx



Requirements_Ws-1 Web Ledger List



application/vnd.openxmlformats-officedo



Upgrade Project.docx



Word (.docx) cument.wordprocessingml.document



.

docx



[Requirement] Sensor Adsorption Pipeline



application/vnd.openxmlformats-officedo



Topic.docx



Word (.docx) cument.wordprocessingml.document



_#.5d3o0c6x v2_.0#.4d6o1cx6



[Requirement #5306] Power Supply Circuit and Circuit Load Project.docx

  Requirement #4616 Power Supply and

Distribution Relationship Delivery Method v2.0.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



     _#1581 _ .docx



Epic_#1581 _Pipeline Delivery Business Upgrade Special Topic.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change Date Size(KB)



Description



  /Original Folder/BDTP



   2/26/2026 2,477.49



/10-PRD/DTX1.0/20-



/20/



2/26/2026



  /Original Folder/BDTP



  5.59



/10-PRD/DTX1.0/20-



/20/Web



  /Original Folder/BDTP



  2/26/2026 11,771.48



/10-PRD/DTX1.0/20-



/20/Web



  /Original Folder/BDTP



  2/26/2026 4,192.38



/10-PRD/DTX1.0/20-



/20/Web



  /Original Folder/BDTP



  2/26/2026 3,607.45



/10-PRD/DTX1.0/20-



/20/Web



2/26/2026 2/26/2026



  /Original Folder/BDTP



  2,695.21



/10-PRD/DTX1.0/20-



/20/Web



  /Original Folder/BDTP



/20-



  3,871.14



/10-PRD/DTX1.0/80-



2/26/2026



  /Original Folder/BDTP



/20-



  267.59



/10-PRD/DTX1.0/80-



2/26/2026



  /Original Folder/BDTP



/20-



  7.04



/10-PRD/DTX1.0/80-



2/26/2026



  /Original Folder/BDTP



/20-



  722.44



/10-PRD/DTX1.0/80-



  /Original Folder/BDTP    /10-PRD/DTX1.0/80 2/26/2026 4,455.43 BDTP



/20/



  /Original Folder/BDTP    /10-PRD/DTX1.0/80 2/26/2026 6,342.77 BDTP



/20/



  /Original Folder/BDTP    /10-PRD/DTX1.0/80 2/26/2026 10,309.68 BDTP



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX1.0/80 696.76 BDTP



/20/



  /Original Folder/BDTP    /10-PRD/DTX1.0/80 2/26/2026 5,045.30 BDTP



/20/



  /Original Folder/BDTP    /10-PRD/DTX1.0/80 2/26/2026 7,609.80 BDTP



/20/



  /Original Folder/BDTP    /10-PRD/DTX1.0/80 2/26/2026 2,367.23 BDTP



/20/



File Name



Translated Name



Type



MIME type



  _#5620



. [Requirement #5620] On-site Acceptance



application/vnd.openxmlformats-officedo



docx



Special Topic.docx



Word (.docx) cument.wordprocessingml.document



_#2358#3230.docx



[Requirements #2358, #3230] Add editing



application/vnd.openxmlformats-officedo



capabilities to photos and images.docx



Word (.docx) cument.wordprocessingml.document



"_"#4939APP.dRocexvit



  Request #4939 Synchronize Revit issue



application/vnd.openxmlformats-officedo



"Modified" status to App.docx



Word (.docx) cument.wordprocessingml.document



   IBMS ADM .xlsx



[IBMS] Old ADM Equipment Information Point Import Template.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



IBMSADM.

docx



[IBMS] Old Version ADM Upgrade Guide.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  IBMS .xlsx



[IBMS] Accounts Delivery Relationship Configuration Import Template.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx .

docx



Relationship Generation Configuration Table.xlsx

[Asset Management] Implementation of Special Project on Power Supply and Distribution Equipment.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx



Power Supply and Distribution Equipment



application/vnd.openxmlformats-officedo



Import Template.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



  Power Supply and Distribution Equipment - 2.xlsx Import Template - Copy 2.xlsx



    Web App K01.Pad .docx



[Web, App] K01.Pad Application Automatic Upgrade.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX_-_Web&.

docx



DTX - Web-based event tracking and monitoring requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 App



.docx



App Tracking Requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Web.docx



application/vnd.openxmlformats-officedo Web tracking defects and problems.docx Word (.docx) cument.wordprocessingml.document



  V1.13 .docx



Analysis of the impact of forward and



reverse data taking changes in delivery rule



application/vnd.openxmlformats-officedo



V1.13.docx



Word (.docx) cument.wordprocessingml.document



AM..

docx



AM. Floor Model Performance and Interaction Experiments.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP    /10-PRD/DTX1.0/80 2/26/2026 9,570.30 BDTP



/20/



  /Original Folder/BDTP    /10-PRD/DTX1.0/80 2/26/2026 2,435.62 BDTP



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX1.0/80 703.45 BDTP



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX1.0/80  14.06 IBMS ADM



/20/



  /Original Folder/BDTP    /10-PRD/DTX1.0/80  2/26/2026 4,456.85 IBMS ADM



/20/



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX1.0/80  14.98 IBMS ADM



/20/



2/26/2026



24.29 /Origina/1l0F-oPlRdeDr//DBDTXT1P.0/80-//20-



  /Original Folder/BDTP    /10-PRD/DTX1.0/80 2/26/2026 2,303.32



/20/



2/26/2026



135.35 /Origina/1l0F-oPlRdeDr//DBDTXT1P.0/80-//20-



2/26/2026



21.26 /Origina/1l0F-oPlRdeDr//DBDTXT1P.0/80-//20-



2/26/2026



  /Original Folder/BDTP



/20-



  975.59



/10-PRD/DTX1.0/90-



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX1.0/90 148.66



/20/90-



2/26/2026



  /Original Folder/BDTP    /10-PRD/DTX1.0/90 35.55



/20/90-



  /Original Folder/BDTP    /10-PRD/DTX1.0/90 2/26/2026 2,637.52



/20/90-



2/26/2026 2/26/2026



  /Original Folder/BDTP



/20-



  4,943.24



/10-PRD/DTX1.0/



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/86-BDTP



 363.30 /App



File Name



Translated Name



Type



MIME type



KZ._.docx



application/vnd.openxmlformats-officedo KZ.Equipment Group_Unit Experiment.docx Word (.docx) cument.wordprocessingml.document



DDC.docx



DDC Wiring Scheme Experiment.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



v1.0.

docx



Overall Design of Business Experiment Platform (v1.0).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 OPS-



OPS Instantiation Results Interface [PRD].docx [PRD].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 ops-



[PRD].docx



ops-Artificial Complement Interface [PRD].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



   ops



25-Q2 Q3 .docx ops iterations [25-Q2, Q3].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Menu configuration items were iterated and



application/vnd.openxmlformats-officedo



8



.docx launched in early August.docx



Word (.docx) cument.wordprocessingml.document



 ops



.docx



OPS Function Introduction.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  ops



25-Q1 .docx



ops iteration [25-Q1].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  20231230 - .docx



20231230 Iteration - Pre-release.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 20240130 .docx



Iteration 20240130.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



_-_.docx _-_1206.

docx



Deployment Documentation - Development



application/vnd.openxmlformats-officedo



Environment.docx



Word (.docx) cument.wordprocessingml.document



Deployment Documentation - 1206 (Test Environment).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



_-_.docx



Deployment Documentation - Test Environment.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  20231230 - .docx .docx .docx .docx .docx



20231230 Iteration - Production.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



City Gas Price Survey.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Carbon Emission Factor Data Service.docx Word (.docx) cument.wordprocessingml.document



Project-level electricity price data service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Carbon Emission Responsibility Factor Data Service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/86-BDTP



 161.23 /Web



2/26/2026



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/86-BDTP



 365.90 /Web



  /Original Folder/BDTP



/20-



  /10-PRD/DTX1.0/86-BDTP



 2/26/2026 1,359.80 /Web



  /Original Folder/BDTP



/20-



   2/27/2026 9,411.27



/10-PRD/



/OPS



  /Original Folder/BDTP



/20-



   2/27/2026 3,011.01



/10-PRD/



/OPS



  /Original Folder/BDTP



/20-



   2/27/2026 4,564.44



/10-PRD/



/OPS



  /Original Folder/BDTP



/20-



   2/27/2026 1,548.81



/10-PRD/



/OPS



  /Original Folder/BDTP



/20-



   2/27/2026 6,062.51



/10-PRD/



/OPS



  /Original Folder/BDTP



/20-



   2/27/2026 11,841.06



/10-PRD/



/OPS



2/27/2026



5.17 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



4.72 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



6.14 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



5.09 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



6.18 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



5.18 /Origina/1l0F-oPlRdeDr//BDTP///20-



  /Original Folder/BDTP



/20-



   2/27/2026 9,083.65



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/27/2026 115.10



/10-PRD/



/



2/27/2026



7.87 /Origina/1l0F-oPlRdeDr//BDTP//20-



2/27/2026



6.72 /Origina/1l0F-oPlRdeDr//BDTP//20-



File Name

.docx .xlsx .docx



Translated Name



Type



MIME type



City Time-of-Use Electricity Price Data Service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Electricity price and carbon emission factor



application/vnd.openxmlformats-officedo



related codes.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



City Gas Price Inquiry Interface.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-2025.xlsx



Electricity Price Data - 2025.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.url



Electricity price collection method.url



  /



text/x-url



-2026.url



Electricity price data - 2026.url



  /



text/x-url



-202601.pdf



Fujian-202601.pdf



 PDF



application/pdf



-202601.png



Guangzhou-202601.png



 (PNG) image/png



-202601.pdf



Shenzhen-202601.pdf



 PDF



application/pdf



-202601.pdf



Jiangsu-202601.pdf



 PDF



application/pdf



-202601.png



Hubei-202601.png



 (PNG) image/png



-202601.pdf



Beijing-202601.pdf



 PDF



application/pdf



-202601.pdf



Shanghai-202601.pdf



 PDF



application/pdf



-202602.pdf



Shanghai-202602.pdf



 PDF



application/pdf



-202602.png



Hubei-202602.png



 (PNG) image/png



-202602.pdf



Fujian-202602.pdf



 PDF



application/pdf



-202602.pdf



Beijing-202602.pdf



 PDF



application/pdf



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/20-



   2/27/2026 1,612.17



/10-PRD/



/



2/27/2026



14.29 /Origina/1l0F-oPlRdeDr//BDTP//20-



2/27/2026



5.64 /Origina/1l0F-oPlRdeDr//BDTP//20-



2/27/2026



40.48 /Origina/1l0F-oPlRdeDr//BDTP//2/0-



2/27/2026



0.11 /Origina/1l0F-oPlRdeDr//BDTP//2/0-



2/27/2026



0.11 /Origina/1l0F-oPlRdeDr//BDTP//2/0-



2/27/2026



193.47 /Origina//1l0F-oPlRdeDr//B/2D0T2P601//2/0-



2/27/2026



457.20 /Origina//1l0F-oPlRdeDr//B/2D0T2P601//2/0-



2/27/2026



121.80 /Origina//1l0F-oPlRdeDr//B/2D0T2P601//2/0-



2/27/2026



271.42 /Origina//1l0F-oPlRdeDr//B/2D0T2P601//2/0-



2/27/2026



904.07 /Origina//1l0F-oPlRdeDr//B/2D0T2P601//2/0-



2/27/2026



172.31 /Origina//1l0F-oPlRdeDr//B/2D0T2P601//2/0-



2/27/2026



169.76 /Origina//1l0F-oPlRdeDr//B/2D0T2P601//2/0-



2/27/2026



168.91 /Origina//1l0F-oPlRdeDr//B/2D0T2P602//2/0-



2/27/2026



901.83 /Origina//1l0F-oPlRdeDr//B/2D0T2P602//2/0-



2/27/2026



192.20 /Origina//1l0F-oPlRdeDr//B/2D0T2P602//2/0-



2/27/2026



172.34 /Origina//1l0F-oPlRdeDr//B/2D0T2P602//2/0-



File Name



Translated Name



Type



MIME type



-202602.pdf



Jiangsu-202602.pdf



 PDF



application/pdf



-202602.pdf



Shenzhen-202602.pdf



 PDF



application/pdf



-202602.jpg .docx



Guangzhou-202602.jpg

Statistical calculations and queries for persistent abnormal data.docx



 (JPEG) image/jpeg

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 [PRD]



V2.0.docx



.docx



V2.0



-20230228.docx

.



xlsx



[PRD] Complement Logic V2.0.docx

Statistical Indicator Calculation Logic for Derivative Data [Deprecated].docx

Persistence Rules V2.0 Feature Changes 20230228.docx

Persistent data data types support various dimensions.xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



   [PRD]x    -accd accm



1y .docx



[PRD]x Applications - Data Analysis Persistent Queries - ACCD and ACCM Support 1y Precision.docx



 .docx



The query object contains information points with manually observed data.docx



  -



. Standard Product - Rules for Persistent



docx



Calculation of Switched Variables.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 [PRD]accmint



application/vnd.openxmlformats-officedo .docx [PRD]accmint Persistence Calculation.docx Word (.docx) cument.wordprocessingml.document



 Query persistent data and correct .docx precision.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Persistence - Logic for Processing



-



. Statistical Indicators Across



docx



Dimensions.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Query persistence rules after instantiation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Counting the number of objects based on information point enumeration values



[PRD].docx



[PRD].docx



 [PRD] .docx



[PRD] Calculation of Persistent Data Current Statistics.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Statistics on the duration of device status



application/vnd.openxmlformats-officedo



.docx within a day.docx



Word (.docx) cument.wordprocessingml.document



 Manually collected data writing and .docx querying.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 .docx



[Deprecated Requirement] Support for



application/vnd.openxmlformats-officedo



writing physical world data to the north.docx Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/27/2026



271.67 /Origina//1l0F-oPlRdeDr//B/2D0T2P602//2/0-



2/27/2026



121.66 /Origina//1l0F-oPlRdeDr//B/2D0T2P602//2/0-



2/27/2026 7,663.23 /Origina//1l0F-oPlRdeDr//B/2D0T2P602//2/0-



  /Original Folder/BDTP



/20-



   2/27/2026 630.67



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/27/2026 3,921.59



/10-PRD/



/



2/27/2026



7.05 /Origina/1l0F-oPlRdeDr//BDTP//20-



  /Original Folder/BDTP



/20-



   2/27/2026 115.13



/10-PRD/



/



2/27/2026



32.19 /Origina/1l0F-oPlRdeDr//BDTP//20-



2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026



387.48 /Origina/1l0F-oPlRdeDr//BDTP//20- 5.12 /Origina/1l0F-oPlRdeDr//BDTP//20-

454.94 /Origina/1l0F-oPlRdeDr//BDTP//20- 839.00 /Origina/1l0F-oPlRdeDr//BDTP//20- 534.40 /Origina/1l0F-oPlRdeDr//BDTP//20-



2/27/2026 2/27/2026



121.76 /Origina/1l0F-oPlRdeDr//BDTP//20- 151.10 /Origina/1l0F-oPlRdeDr//BDTP//20-



2/27/2026 2/27/2026 2/27/2026 2/27/2026

2/27/2026



87.58 /Origina/1l0F-oPlRdeDr//BDTP//20-



  /Original Folder/BDTP



/20-



   2,621.94



/10-PRD/



/



347.45 /Origina/1l0F-oPlRdeDr//BDTP//20-



7.66 /Origina/1l0F-oPlRdeDr//BDTP//20-



1,761.72 /Origina/1l0F-oPlRdeDr//BDTP///20-



File Name



Translated Name



Type



MIME type



  X -



X Application - Edge-Side Aggregation .docx Interface Design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



X-.docx .

docx

.

docx



X Application - Cloud Aggregation Interface



application/vnd.openxmlformats-officedo



Design.docx



Word (.docx) cument.wordprocessingml.document



Multi-project data query and aggregation interface requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Based on information points, batch statistical analysis of device data.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



X-.docx



application/vnd.openxmlformats-officedo X Data Quality - Aggregation Interface.docx Word (.docx) cument.wordprocessingml.document



bdtp.

docx

.docx .docx



Required information points for asset groups calculated by bdtp.docx

Supports the maintenance of information such as responsible persons and departments for equipment and spaces.docx

Asset Ledger Aggregation Interface (Third Batch) "Includes links to the first two batches of documents".docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  MEOS



rwd



MEOS work order group rwd aggregation



application/vnd.openxmlformats-officedo



.docx interface.docx



Word (.docx) cument.wordprocessingml.document



-.docx



Second-hand development - Group data aggregation interface.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



application/vnd.openxmlformats-officedo Device Instance Tree Query Interface.docx Word (.docx) cument.wordprocessingml.document



.docx



Risk Group Aggregation Interface.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-.docx .

docx



Release Log - Data Service.docx

Filter space function type tree based on examples.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Relationship & Routing Interface Upgrade



application/vnd.openxmlformats-officedo



&



[PRD].docx [PRD].docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/27/2026 1,277.61 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026 2,255.68 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



9.40 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



8.30 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026 1,639.55 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026 1,357.52 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026



2,409.96 /Origina/1l0F-oPlRdeDr//BDTP///20- 1,095.61 /Origina/1l0F-oPlRdeDr//BDTP///20- 7,244.59 /Origina/1l0F-oPlRdeDr//BDTP///20- 258.47 /Origina/1l0F-oPlRdeDr//BDTP///20- 1,036.49 /Origina/1l0F-oPlRdeDr//BDTP///20- 335.00 /Origina/1l0F-oPlRdeDr//BDTP///20- 503.13 /Origina/1l0F-oPlRdeDr//BDTP///20- 2,104.96 /Origina/1l0F-oPlRdeDr//BDTP///20- 972.77 /Origina/1l0F-oPlRdeDr//BDTP///20-



File Name



Translated Name



Type



MIME type



.docx



Path Query Communication Consensus.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Query the public pipes in the blocked water



application/vnd.openxmlformats-officedo



space.docx



Word (.docx) cument.wordprocessingml.document



.xlsx



The image library needs to add supported



application/vnd.openxmlformats-officedo



information points. (xlsx)



Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx 

[PRD].docx



Route lookup whitelist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Tag-based route query scenario extension



application/vnd.openxmlformats-officedo



[PRD].docx



Word (.docx) cument.wordprocessingml.document



 3d-object



.docx



3d-object data interface.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



   [ ] 3DMax .docx



[Deprecated] Query 3DMax Models.docx



  [PRD][ ].docx



Load Tree Query [PRD][Convert to Information Point Calculation].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 20240715-



.docx



20240715-Northbound Interface Requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Equipment Positioning Code Adjustment .docx Processing Scheme.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



[PRD].docx



Geometric Data Query [PRD].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Find the number of controllable objects.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-.xlsx



application/vnd.openxmlformats-officedo Interface List - for Encyclopedia Display.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



 Querying objects based on twin values o f .docx information points.docx



-

24.12.31.xlsx



List of required interfaces for northbound traffic - as of 24.12.31.xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



-.xlsx



application/vnd.openxmlformats-officedo Device Location - New and Old Data.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



  /Original Folder/BDTP



    /10-PRD/



/



 2/27/2026 1,519.04



/20/



2/27/2026



357.20 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



4.98 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



23.75 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



13.48 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



189.99 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



66.71 /Origina/1l0F-oPlRdeDr//BDTP///20-



  /Original Folder/BDTP



    /10-PRD/



/



 2/27/2026 1,491.23



/20/



2/27/2026



543.40 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



5.47 /Origina/1l0F-oPlRdeDr//BDTP///20-



  /Original Folder/BDTP



    /10-PRD/



/



 2/27/2026 1,588.71



/20/



2/27/2026



5.55 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



119.95 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



652.08 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



22.75 /Origina/1l0F-oPlRdeDr//BDTP///20-



2/27/2026



85.85 /Origina/1l0F-oPlRdeDr//BDTP///20-



File Name



Translated Name



Type



MIME type



-

24.12.31.xlsx



Full list of data service interfaces - as of 24.12.31.xlsx



  [ ][PRD]



v2.0.docx



-.xlsx



.docx



.xlsx



[Recycled][PRD] Work Calendar v2.0.docx

Knowledge Base Required Additions Confirmed Version.xlsx

Work calendar supports writing result data.docx

The knowledge base needs to be updated.xlsx



 [PRD]



v2.0.docx



.



docx

[]



[PRD].docx



[PRD] Work Calendar v2.0.docx

Batch create time plans and goal plans.docx

[Recycled] Work Calendar Tags and Dictionary Integration [PRD].docx



  3 .docx



3. Project Planning and Professional _- Personnel List - Construction Super

Doctor.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



4.docx -- 1.docx -



4. Project Research Findings Report Super Doctor of Architecture.docx

1. Research and Development Project Approval Resolution - Architectural Super Doctor.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2



--



. 2. Project Proposal - Super Doctor of



docx



Architecture.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2



-



.docx



2. Project Proposal - Digital Delivery Toolset.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



3.docx _ 1.docx -



3. Project Preparation and Professional



application/vnd.openxmlformats-officedo



Personnel List_Digital Delivery Toolset.docx Word (.docx) cument.wordprocessingml.document



1. Research and Development Project Approval Resolution - Digital Delivery Toolset.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  4



-



.docx



4. Project Research Results Report - Digital



application/vnd.openxmlformats-officedo



Delivery Toolset.docx



Word (.docx) cument.wordprocessingml.document



4.docx - 3.docx _



4. Project Research Results Report Building Twin Data Service.docx

3. Project Compilation and Professional Personnel List_Architectural Twin Data Service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/27/2026



70.45 /Origina/1l0F-oPlRdeDr//BDTP///20-



  /Original Folder/BDTP



/20-



   2/27/2026 1,103.38



/10-PRD/



/



2/27/2026



  /Original Folder/BDTP



/20-



   48.75



/10-PRD/



/



2/27/2026



  /Original Folder/BDTP



/20-



   5.57



/10-PRD/



/



2/27/2026



  /Original Folder/BDTP



/20-



   63.30



/10-PRD/



/



  /Original Folder/BDTP



/20-



   2/27/2026 6,554.00



/10-PRD/



/



2/27/2026



  /Original Folder/BDTP



/20-



   5.86



/10-PRD/



/



2/27/2026



  /Original Folder/BDTP



/20-



   7.79



/10-PRD/



/



2/26/2026



21.81 /Origina2/6l00F2-o3lder/BDT/P/2023/3-/20-



2/26/2026



18.93 /Origina2/6l00F2-o3lder/BDT/P/2023/3-/20-



2/26/2026



17.21 /Origina/26l00F2-o3lder/BDT/P/2023/3-/20-



2/26/2026



93.80 /Origina2/6l00F2-o3lder/BDT/P/2023/3-/20-



2/26/2026



184.39 /Origina/6l0-F2-o0ld2e3r/BDT/P/2023//20-



2/26/2026



18.69 /Origina/6l0-F2-o0ld2e3r/BDT/P/2023//20-



2/26/2026



19.83 /Origina/6l0-F2-o0ld2e3r/BDT/P/2023//20-



2/26/2026



21.68 /Origina/6l0-F2-o0ld2e3r/BDT/P/2023//20-



2/26/2026



23.70 /Origina/6l0-F2-o0ld2e3r/BDT/P/2023//20-



2/26/2026



18.11 /Origina/6l0-F2-o0ld2e3r/BDT/P/2023//20-



File Name



Translated Name



Type



MIME type



  2



-



.docx



2. Project Proposal - Architectural Twin Data Service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



1. Research and Development Project



  1



-



Approval Resolution - Building Twin Data



.docx



Service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



2. Project Proposal - Smart Management



  2



-



Service Product for Equipment and Facility



application/vnd.openxmlformats-officedo



.docx



Assets.docx



Word (.docx) cument.wordprocessingml.document



3_.

docx



3. Project Planning and Professional Personnel List_Smart Collaborative Management Service Product for Equipment and Facility Assets.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



1. Research and Development Project



Approval Resolution - Smart Collaborative



  1



-



Management Service Product for



.docx Equipment and Facility Assets.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



4. Project Research Results Report - Smart



  4



-



Collaborative Management Service Product



application/vnd.openxmlformats-officedo



.docx



for Equipment and Facility Assets.docx



Word (.docx) cument.wordprocessingml.document



&.xls



Staffing Information & List of Professionals.xls



Excel (.xls) application/vnd.ms-excel



 Departmental Work Schedule -20240528.xlsx 20240528.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



4-V2.0.docx- 1-V2.0.docx- 3-V2.0.docx_



4. Project Research Results Report - Digital



application/vnd.openxmlformats-officedo



Delivery Toolset - V2.0.docx



Word (.docx) cument.wordprocessingml.document



1. Research and Development Project



Approval Decision - Digital Delivery Toolset



application/vnd.openxmlformats-officedo



- V2.0.docx



Word (.docx) cument.wordprocessingml.document



3. Project Preparation and Professional Personnel List_Digital Delivery Toolset V2.0.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2



-



-V2.0.docx



2. Project Proposal - Digital Delivery Toolset



application/vnd.openxmlformats-officedo



- V2.0.docx



Word (.docx) cument.wordprocessingml.document



README.md



README.md



  /



text/markdown



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Web Client



   Web DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



   Web DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Web Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



188.43 /Origina/6l0-F2-o0ld2e3r/BDT/P/2023//20-



2/26/2026



20.12 /Origina/6l0-F2-o0ld2e3r/BDT/P/2023//20-



2/26/2026



101.79 /Origina/6l0F-older/BDT/P-20230/4220023//20-



2/26/2026



32.29 /Origina/6l0F-older/BDT/P-20230/4220023//20-



2/26/2026



21.37 /Origina/6l0F-older/BDT/P-20230/4220023//20-



2/26/2026



23.08 /Origina/6l0F-older/BDT/P-20230/4220023//20-



2/26/2026



  /Original Folder/BDTP



   65.50



/60-



/



/20/2024



2/26/2026



  /Original Folder/BDTP



   57.90



/60-



/



/20/2024



2/26/2026



23.00 /Origina/6l0-FV-o2ld.0e-r2/B0D24T/P/2024//20-



2/26/2026



21.03 /Origina/6l0-FV-o2ld.0e-r2/B0D24T/P/2024//20-



2/26/2026



20.31 /Origina/6l0-FV-o2ld.0e-r2/B0D24T/P/2024//20-



2/26/2026



187.02 /Origina/6l0-FV-o2ld.0e-r2/B0D24T/P/2024//20-



2/26/2026



  /Original Folder/BDTP



/20-



   1.49



/60-



/ /20250122



2/26/2026



100.54 /Origina/6l0F-older/BDT/P/20W2e5b0122/DT/2X0/-



2/26/2026 26,078.42 /Origina/6l0F-older/BDT/P/20W2e5b0122/DT/2X0/-



2/26/2026



15.53 /Origina/6l0F-older/BDT/P/20W2e5b0122/DT/2X0/-



File Name



Translated Name



Type



MIME type



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



  2_



-



   Revit DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Revit Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Revit Terminal



   Revit DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  3_



--



3_Code Reference--Digital Twin Platform



   APP DTX .docx Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



--



   APP DTX .docx



2_Instruction Manual--Digital Twin Platform Digital Delivery System APP (DTX).docx



  1_   DTX .docx



-APP



1_Copyright Application Information Confirmation Form -- Digital Twin Platform Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



  2_



--



   APP DTX .docx



2_Instruction Manual--Digital Twin Platform Digital Delivery System APP (DTX).docx



  1_   DTX .docx



-APP



1_Copyright Application Information Confirmation Form -- Digital Twin Platform Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  3_



--



3_Code Reference--Digital Twin Platform



   APP DTX .docx Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Digital Delivery Toolset.docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



94.50 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026



14.84 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026



94.28 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026 3,537.53 /Origina/6l0F-older/BDT/P/20R2e5v0it122/D/T2X0/-



2/26/2026



118.55 /Origina/6l0F-older/BDT/P/20R2e5v0it122/D/T2X0/-



2/26/2026



14.42 /Origina/6l0F-older/BDT/P/20R2e5v0it122/D/T2X0/-



2/26/2026



150.40 /Origina/6l0F-older/BDT/P/20A2P5P0122/DT/2X0/-



2/26/2026 8,224.58 /Origina/6l0F-older/BDT/P/20A2P5P0122/DT/2X0/-



2/26/2026



16.23 /Origina/6l0F-older/BDT/P/20A2P5P0122/DT/2X0/-



2/26/2026



110.70 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026



16.80 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026



66.82 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026 75,678.83 /Origina/6l0F-older/BDT/P/20A2P5P0122/DT/2X0/-



2/26/2026



16.23 /Origina/6l0F-older/BDT/P/20A2P5P0122/DT/2X0/-



2/26/2026



121.58 /Origina/6l0F-older/BDT/P/20A2P5P0122/DT/2X0/-



2/26/2026



131.98 /Origina/6l0F-older/BDT/P/20250122//20/-



File Name



Translated Name



Type



MIME type



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Digital Delivery Toolset.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



   Revit DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Revit Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Revit Terminal



   Revit DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



  2_



-



   Web DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Web Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Web Client



   Web DTX .docx (DTX).docx



.xlsx



Software copyright application details (summary).xlsx



  1_   DTX .docx



-APP



1_Copyright Application Information Confirmation Form -- Digital Twin Platform Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



15.95 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026 124,899.96 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026



14.42 /Origina/6l0F-older/BDT/P/20R2e5v0it122/D/T2X0/-



2/26/2026 1,390.99 /Origina/6l0F-older/BDT/P/20R2e5v0it122/D/T2X0/-



2/26/2026



126.75 /Origina/6l0F-older/BDT/P/20R2e5v0it122/D/T2X0/-



2/26/2026



14.84 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026



77.83 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026



92.37 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026



16.80 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026



87.39 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026



89.90 /Origina/6l0F-older/BDT/P/20250122//20/-



2/26/2026 10,575.72 /Origina/6l0F-older/BDT/P/20W2e5b0122/DT/2X0/-



2/26/2026



15.53 /Origina/6l0F-older/BDT/P/20W2e5b0122/DT/2X0/-



2/26/2026



98.27 /Origina/6l0F-older/BDT/P/20W2e5b0122/DT/2X0/-



2/26/2026



  /Original Folder/BDTP



/20-



   57.89



/60-



/ /20220906



2/26/2026



16.25 /Origina/6l0F-older/BDT/PAP/2P0220D90T6X//20-



File Name



Translated Name



Type



MIME type



  2_



--



   APP DTX .docx



2_Instruction Manual--Digital Twin Platform



application/vnd.openxmlformats-officedo



Digital Delivery System APP (DTX).docx Word (.docx) cument.wordprocessingml.document



  3_



--



3_Code Reference--Digital Twin Platform



   APP DTX .docx Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



   Web DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Web Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Web Client



   Web DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Revit Terminal



   Revit DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



   Revit DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Revit Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



  2_



-



. 2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



docx



Weather Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



  3_



-



.docx



3_Code Reference - Digital Twin Platform Weather Service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Building Digital Operation Management Platform.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Building Digital



application/vnd.openxmlformats-officedo



Operation and Management Platform.docx Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026 76,863.68 /Origina/6l0F-older/BDT/PAP/2P0220D90T6X//20-



2/26/2026



53.20 /Origina/6l0F-older/BDT/PAP/2P0220D90T6X//20-



2/26/2026 20,960.54 /Origina/6l0F-older/BDT/PWe/2b0220D90T6X//20-



2/26/2026



70.64 /Origina/6l0F-older/BDT/PWe/2b0220D90T6X//20-



2/26/2026



14.42 /Origina/6l0F-older/BDT/PWe/2b0220D90T6X//20-



2/26/2026



92.22 /Origina/6l0F-older/BDT/PRe/v2i0t2209D0T6X//20-



2/26/2026



16.51 /Origina/6l0F-older/BDT/PRe/v2i0t2209D0T6X//20-



2/26/2026 7,314.35 /Origina/6l0F-older/BDT/PRe/v2i0t2209D0T6X//20-



2/26/2026



76.38 /Origina/6l0F-older/BDT/P/20220906//20-



2/26/2026



14.34 /Origina/6l0F-older/BDT/P/20220906//20-



2/26/2026



43.18 /Origina/6l0F-older/BDT/P/20220906//20-



2/26/2026



15.65 /Origina/6l0F-older/BDT/P/20220906//20-



2/26/2026



65.18 /Origina/6l0F-older/BDT/P/20220906//20-



  /Original Folder/BDTP



/20-



    /60-



/ /20220906/



 2/26/2026 68,039.53



2/26/2026



123.86 /Origina/6l0F-older/BDT/P/20220906//20-



2/26/2026



15.12 /Origina/6l0F-older/BDT/P/20220906//20-



File Name



Translated Name



Type



MIME type



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  -



[National Version] Product Testing Function



 List - Digital Twin Platform Data Computing



V1.0.doc



Service Platform V1.0.doc



Word (.doc) application/msword



  V1.0.docx



Non-embedded software environment -



Digital twin platform data computing service



application/vnd.openxmlformats-officedo



platform V1.0.docx



Word (.docx) cument.wordprocessingml.document



  V1.0.docx



User Manual - Digital Twin Platform Data Computing Service Platform V1.0.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.zip .xlsx



Supplementary Test Instructions.zip

Software copyright application details (summary).xlsx



 (.zip) application/x-zip-compressed

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  3_



--



3_Code Reference--Digital Twin Platform



   APP DTX .docx Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



--



   APP DTX .docx



2_Instruction Manual--Digital Twin Platform Digital Delivery System APP (DTX).docx



  1_   DTX .docx



-APP



1_Copyright Application Information Confirmation Form -- Digital Twin Platform Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



   Revit DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Revit Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Revit Terminal



   Revit DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



54.65 /Origina/6l0F-older/BDT/P/20220906//20-



2/26/2026



45.83 /Origina/6l0F-older/BDT/P/20220906//20-



2/26/2026



94.00 /Origina/6l0F-older/BDT/P/20220906//20-



2/26/2026



18.13 /Origina/6l0F-older/BDT/P/20220906//20-



2/26/2026



52.81 /Origina/6l0F-older/BDT//P2024/210022220-906//20-



2/26/2026



14.47 /Origina/6l0F-older/BDT//P2024/210022220-906//20-



2/26/2026



92.93 /Origina/6l0F-older/BDT//P2024/210022220-906//20-



2/26/2026



50.70 /Origina/6l0F-older/BDT//P2024/210022220-906//20-



2/26/2026



  /Original Folder/BDTP



/20-



   57.03



/60-



/ /20241227



2/26/2026



119.98 /Origina/6l0F-older/BDT/P/20A2P4P1227/DT/2X0/-



2/26/2026 75,678.83 /Origina/6l0F-older/BDT/P/20A2P4P1227/DT/2X0/-



2/26/2026



16.23 /Origina/6l0F-older/BDT/P/20A2P4P1227/DT/2X0/-



2/26/2026 1,390.99 /Origina/6l0F-older/BDT/P/20R2e4v1it227/D/T2X0/-



2/26/2026



50.56 /Origina/6l0F-older/BDT/P/20R2e4v1it227/D/T2X0/-



2/26/2026



14.42 /Origina/6l0F-older/BDT/P/20R2e4v1it227/D/T2X0/-



File Name



Translated Name



Type



MIME type



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



  3_



-



.docx



3_Code Reference - Digital Twin Platform Data Computing Service.docx



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Web Client



   Web DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



   Web DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Web Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



  3_



-



.docx



3_Code Reference - Digital Twin Platform Data Interface Service.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Revit Terminal



   Revit DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



   Revit DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Revit Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



89.90 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



16.80 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



64.67 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



94.86 /Origina/6l0F-older/BDT/P/20W2e4b1227/DT/2X0/-



2/26/2026



15.53 /Origina/6l0F-older/BDT/P/20W2e4b1227/DT/2X0/-



2/26/2026 10,575.72 /Origina/6l0F-older/BDT/P/20W2e4b1227/DT/2X0/-



2/26/2026



77.83 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



14.84 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



49.10 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



14.84 /Origina/6l0F-older/BDT/P/20241227//20-/



2/26/2026



62.10 /Origina/6l0F-older/BDT/P/20241227//20-/



2/26/2026



85.34 /Origina/6l0F-older/BDT/P/20241227//20-/



2/26/2026



70.00 /Origina/6l0F-older/BDT/P/2024R1e2v2it7//2D0T-X/



2/26/2026 4,038.41 /Origina/6l0F-older/BDT/P/2024R1e2v2it7//2D0T-X/



2/26/2026



14.42 /Origina/6l0F-older/BDT/P/2024R1e2v2it7//2D0T-X/



File Name



Translated Name



Type



MIME type



  2_



--



   APP DTX .docx



2_Instruction Manual--Digital Twin Platform



application/vnd.openxmlformats-officedo



Digital Delivery System APP (DTX).docx Word (.docx) cument.wordprocessingml.document



  3_



--



3_Code Reference--Digital Twin Platform



   APP DTX .docx Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  1_   DTX .docx



-APP



1_Copyright Application Information Confirmation Form -- Digital Twin Platform Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Web Client



   Web DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



   Web DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Web Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



  1_   DTX .docx



-APP



1_Copyright Application Information Confirmation Form -- Digital Twin Platform Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



--



   APP DTX .docx



2_Instruction Manual--Digital Twin Platform



application/vnd.openxmlformats-officedo



Digital Delivery System APP (DTX).docx Word (.docx) cument.wordprocessingml.document



  3_



--



3_Code Reference--Digital Twin Platform



   APP DTX .docx Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Revit Terminal



   Revit DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026 84,275.16 /Origina/6l0F-older/BDT/P/2024A1P2P27//D20T-X/



2/26/2026



129.21 /Origina/6l0F-older/BDT/P/2024A1P2P27//D20T-X/



2/26/2026



16.23 /Origina/6l0F-older/BDT/P/2024A1P2P27//D20T-X/



2/26/2026



162.52 /Origina/6l0F-older/BDT/P/2024W1e2b27//D20T-X/



2/26/2026 36,631.09 /Origina/6l0F-older/BDT/P/2024W1e2b27//D20T-X/



2/26/2026



15.53 /Origina/6l0F-older/BDT/P/2024W1e2b27//D20T-X/



2/26/2026



16.80 /Origina/6l0F-older/BDT/P/20241227//20-/



2/26/2026



72.29 /Origina/6l0F-older/BDT/P/20241227//20-/



2/26/2026



127.20 /Origina/6l0F-older/BDT/P/20241227//20-/



2/26/2026



16.23 /Origina/6l0F-older/BDT/P/20A2P4P1227/DT/2X0/-



2/26/2026 8,224.58 /Origina/6l0F-older/BDT/P/20A2P4P1227/DT/2X0/-



2/26/2026



114.94 /Origina/6l0F-older/BDT/P/20A2P4P1227/DT/2X0/-



2/26/2026



14.42 /Origina/6l0F-older/BDT/P/20R2e4v1it227/D/T2X0/-



2/26/2026



58.13 /Origina/6l0F-older/BDT/P/20R2e4v1it227/D/T2X0/-



File Name



Translated Name



Type



MIME type



  2_



-



   Revit DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Revit Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



  2_



-



   Web DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Web Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Web Client



   Web DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



1_.docx .xlsx



1_Copyright Application Information Confirmation Form.docx

Software copyright application details (summary).xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Revit Terminal



   Revit DTX .docx (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



   Revit DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Revit Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



  2_



-



   Web DTX .docx



2_Instruction Manual - Digital Twin Platform



Digital Delivery System Web Terminal



application/vnd.openxmlformats-officedo



(DTX).docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026 3,537.53 /Origina/6l0F-older/BDT/P/20R2e4v1it227/D/T2X0/-



2/26/2026 26,078.42 /Origina/6l0F-older/BDT/P/20W2e4b1227/DT/2X0/-



2/26/2026



15.53 /Origina/6l0F-older/BDT/P/20W2e4b1227/DT/2X0/-



2/26/2026



84.85 /Origina/6l0F-older/BDT/P/20W2e4b1227/DT/2X0/-



2/26/2026



94.50 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



58.26 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



14.84 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



66.82 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



117.26 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



16.80 /Origina/6l0F-older/BDT/P/20241227//20/-



2/26/2026



  /Original Folder/BDTP



/20-



   58.06



/60-



/ /20231219



2/26/2026



14.37 /Origina/6l0F-older/BDT/PRe/v2i0t2312D1T9X//20-



2/26/2026



70.00 /Origina/6l0F-older/BDT/PRe/v2i0t2312D1T9X//20-



2/26/2026 4,038.41 /Origina/6l0F-older/BDT/PRe/v2i0t2312D1T9X//20-



2/26/2026 33,261.16 /Origina/6l0F-older/BDT/PWe/2b0231D21T9X//20-



2/26/2026



14.75 /Origina/6l0F-older/BDT/PWe/2b0231D21T9X//20-



File Name



Translated Name



3_Code Reference - Digital Twin Platform



  3_



-



Digital Delivery System Web Client



   Web DTX .docx (DTX).docx



  1_   DTX .docx



-APP



1_Copyright Application Information Confirmation Form -- Digital Twin Platform Digital Delivery System APP (DTX).docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  3_



--



3_Code Reference--Digital Twin Platform



   APP DTX .docx Digital Delivery System APP (DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



--



   APP DTX .docx



2_Instruction Manual--Digital Twin Platform



application/vnd.openxmlformats-officedo



Digital Delivery System APP (DTX).docx Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Weather Service.docx



Word (.docx) cument.wordprocessingml.document



  2_



-



. 2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



docx



Weather Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Interface Service.docx



Word (.docx) cument.wordprocessingml.document



  3_



-



.docx



3_Code Reference - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



  2_



-



.docx



2_Instruction Manual - Digital Twin Platform



application/vnd.openxmlformats-officedo



Data Computing Service.docx



Word (.docx) cument.wordprocessingml.document



 1_Copyright Application Information



1_



.docx Confirmation Form.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX.docx



DTX Capability Range Description.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx



Model Complexity Calculator.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 DTX-PadApp_ .docx



DTX-PadApp_Map Operation and General



application/vnd.openxmlformats-officedo



Function Description.docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



99.60 /Origina/6l0F-older/BDT/PWe/2b0231D21T9X//20-



2/26/2026



15.34 /Origina/6l0F-older/BDT/PAP/2P0231D21T9X//20-



2/26/2026



129.21 /Origina/6l0F-older/BDT/PAP/2P0231D21T9X//20-



2/26/2026 83,787.41 /Origina/6l0F-older/BDT/PAP/2P0231D21T9X//20-



2/26/2026



46.70 /Origina/6l0F-older/BDT/P/20231219//20-



2/26/2026



78.42 /Origina/6l0F-older/BDT/P/20231219//20-



2/26/2026



14.34 /Origina/6l0F-older/BDT/P/20231219//20-



2/26/2026



132.96 /Origina/6l0F-older/BDT/P/20231219//20-



2/26/2026



15.09 /Origina/6l0F-older/BDT/P/20231219//20-



2/26/2026



62.10 /Origina/6l0F-older/BDT/P/20231219//20-



2/26/2026



66.64 /Origina/6l0F-older/BDT/P/20231219//20-



2/26/2026



125.55 /Origina/6l0F-older/BDT/P/20231219//20-



2/26/2026



16.08 /Origina/6l0F-older/BDT/P/20231219//20-



2/26/2026



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



  64.63



20240630



2/26/2026



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



  6.20



20240630



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



    2/26/2026 93,114.63



20240630 /02_



_Pad



File Name



Translated Name



 DTX-PadApp_ .docx



DTX-PadApp Overview.docx



 DTX-PadApp_  .docx



DTX-PadApp Path Planning Service [Including on-site inspection, system construction status, and offline data synchronization].docx



04-.docx



04-Power Supply and Distribution Relationship Delivery.docx



 03-



.docx



05-.docx



03-Relationship Survey.docx

05-Delivery of Fluid Pipeline Network Information.docx



 01-



.docx



 02-



.docx



01-Space Verification.docx

02-Mechanical and Electrical Verification.docx



09-.docx



09-Synchronize Offline Data.docx



07-.docx



07-Stage On-site Acceptance.docx



06-.docx 08-.docx



06-Relationship Attribute Delivery.docx

08-Project Completion and On-site Acceptance.docx



06-.docx



06-Relationship Attribute Delivery.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



    2/26/2026 3,235.13



20240630 /02_



_Pad



2/26/2026



2,205.08 //0O1ri_gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



    20240630 /02_



_Pad



 2/26/2026 15,536.29 /02_



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



    20240630 /02_



_Pad



 2/26/2026 78,724.74 /02_



2/26/2026



4,550.19 //0O2ri_gina/24l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



    20240630 /02_



_Pad



 2/26/2026 99,154.63 /02_



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



    20240630 /02_



_Pad



 2/26/2026 222,489.52 /02_



2/26/2026



3,882.13 //O02ri_gina/24l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



3,415.51 //0O2ri_gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



1,692.56 //O02ri_gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



3,449.80 //0O2ri_gina/24l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



4.71 //O03ri_gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



File Name

07-.docx 08-IOT.docx



Translated Name

07-Delivery of Fluid Pipeline Network Information.docx

08-IoT Operation and Maintenance Work Order Processing.docx



 02-



.docx



02-Space Verification.docx



 01-



.docx



05-.docx



01-On-site verification.docx

05-Power Supply and Distribution Relationship Delivery.docx



09-.docx



 03-



.docx



09-Synchronize Offline Data.docx

03-Mechanical and Electrical Inspection.docx



 04-



.docx



04-Relationship Survey.docx



  Revit



How to switch Revit client .docx environments.docx



 DTX-Revit



.docx DTX-Revit Client User Manual.docx



 DTX-Web_ .docx



DTX-Web_General Functions and Operations of Ledger Lists.docx



 DTX-Web_ .docx



DTX-Web Overview.docx



04-.docx



04-Planning and Research Path.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



4.70 //O03ri_gina/24l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



244.67 //O03ri_gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



4.70 //0O3ri_gina/24l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



3,894.12 //O03ri_gina/24l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



4.72 //0O3ri_gina/24l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



4.71 //0O3ri_gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



4.71 //O03ri_gina/24l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



4.70 //0O3ri_gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-2D_TX_v1__Pa/2d0-



2/26/2026



60.50 /Origina/24l00F2-o4l0d6e3r/0BDT/0P/10-3D_TX_v1__/20-



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



    2/26/2026 8,552.40



20240630 /03_



_



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



    2/26/2026 1,246.69



20240630 /01_



_Web



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



    2/26/2026 1,204.38



20240630 /01_



_Web



2/26/2026



576.87 //0O1ri-gina/24l00F2-o4l0d6e3r/0BDT/0P/10-1D_TX_v1__W/e2b0-



File Name



05-.docx



03-.docx



01---.docx



02-.docx



 06-



.docx



 02-Revit



.docx



 01-Revit



.docx



05-.docx



01-.docx



04-.docx



 03-



.docx



02-.docx



Translated Name



Type



MIME type



05-Survey Results List.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



03-Survey Questionnaire and Interview.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-Building-Main Functional Areas-Floors.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Archived Project Materials.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



06-Report Materials.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Revit Model Upload Log.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-Revit Model Issues.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo 05-Main Functional Area Completion.docx Word (.docx) cument.wordprocessingml.document



01-Initialization and Delivery.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



04-Phase Data Release.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



03-Report Materials.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Statistics on Deliverables.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



391.86 //0O1ri-gina/24l00F2-o4l0d6e3r/0BDT/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



532.08 //0O1ri-gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



2,326.76 //0O1ri-gina/24l00F2-o4l0d6e3r/0BDT/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



1,888.23 //0O1ri-gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



1,680.50 //0O1ri-gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



1,075.88 //0O2ri-gina/24l00F2-o4l0d6e3r//00B2D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



5,054.33 //O02ri-gina/24l00F2-o4l0d6e3r//00B2D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



551.88 //0O2ri-gina/24l00F2-o4l0d6e3r//00B1D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



692.26 //O02ri-gina/24l00F2-o4l0d6e3r//00B1D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



353.32 //O02ri-gina/24l00F2-o4l0d6e3r//00B1D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



5,673.33 //0O2ri-gina2/4l00F2-o4l0d6e3r//00B1D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



180.59 //0O2ri-gina2/4l00F2-o4l0d6e3r//00B1D-T/0P/10-1D_TX_v1__W/e2b0-



File Name



03-.docx



 01-



.docx



 05- .docx



14-.docx



08-.docx



 09-



.docx



 06- .docx



11-.docx



 07- .docx



10-.docx



 02-



.docx



 12-O2O



.docx



Translated Name 03-Main Functional Areas.docx 01-Project Information.docx 05-Vertical Shaft.docx 14-Automatic Generation System.docx 08-Reverse Pipeline Generation.docx 09-Equipment Group.docx 06-Equipment.docx 11-Digital Delivery Name.docx 07-System.docx 10-Information Point Calculation.docx 02-Building Floors.docx 12-O2O Names and Codes.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



501.37 //O02ri-gina2/4l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



1,072.24 //0O2ri-gina/24l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



968.46 //0O2ri-gina/24l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



500.05 //0O2ri-gina/24l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



400.31 //0O2ri-gina/24l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



1,670.57 //0O2ri-gina2/4l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



1,865.62 //0O2ri-gina/24l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



978.87 //0O2ri-gina/24l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



1,053.02 //O02ri-gina/24l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



257.95 //0O2ri-gina/24l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



863.40 //0O2ri-gina2/4l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026 12,640.90 //O02ri-gina/24l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



File Name



Translated Name



Type



MIME type



13-.docx



13-Generate QR code encoding.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 04-



.docx



04-Business Space.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-.docx



02-Manual Delivery Relationship.docx



03-Relationship Delivery Tool [Including



automatic relationship calculation,



calculation of relationship information



 03-



points, power supply and



 distribution-specific delivery, calculation of



.docx loops and loads].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 01-



.docx



01-Relationship Query.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



03-.docx



03-Stage Acceptance Results.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-.docx



02-Stage Acceptance Sampling.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



05-.docx



05-Project Completion and Acceptance Results.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



04-.docx



04-Project Completion Acceptance Sampling.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 01-AI



.docx



01-AI Data Verification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-.docx



application/vnd.openxmlformats-officedo 02-Import System Binding Point Table.docx Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



6,748.73 //O02ri-gina/24l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



3,372.06 //O02ri-gina/24l00F2-o4l0d6e3r//00B3D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



2,478.19 //O02ri-gina2/4l00F2-o4l0d6e3r//00B4D-T/0P/10-1D_TX_v1__W/e2b0-



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



4,645.57 //O02ri-gina2/4l00F2-o4l0d6e3r//00B4D-T/0P/10-1D_TX_v1__W/e2b0- 238.35 //O02ri-gina/24l00F2-o4l0d6e3r//00B4D-T/0P/10-1D_TX_v1__W/e2b0- 853.03 //O02ri-gina/24l00F2-o4l0d6e3r//00B5D-T/0P/10-1D_TX_v1__W/e2b0- 1,903.03 //0O2ri-gina/24l00F2-o4l0d6e3r//00B5D-T/0P/10-1D_TX_v1__W/e2b0- 924.54 //O02ri-gina/24l00F2-o4l0d6e3r//00B5D-T/0P/10-1D_TX_v1__W/e2b0- 355.41 //O02ri-gina/24l00F2-o4l0d6e3r//00B5D-T/0P/10-1D_TX_v1__W/e2b0- 3,103.61 //O02ri-gina/24l00F2-o4l0d6e3r//00B5D-T/0P/10-1D_TX_v1__W/e2b0- 365.22 //O02ri-gina2/4l00F2-o4l0d6e3r//00B6D-IT/O0P/T10-1D_TX_v1__W/e2b0-



File Name



 03-



.docx



 01-IOT



.docx



 07- .docx



 05- .docx



03-.docx



 01-



.docx



 06- .docx



10-.docx



 08-



.docx



 02-



.docx



 04-



.docx



 09-O2O



.docx



Translated Name 03-Debugging Complete.docx 01-IoT Information Pre-delivery.docx 07-System.docx 05-Vertical Shaft.docx 03-Main Functional Areas.docx 01-Project Information.docx 06-Equipment.docx 10-Generate QR code encoding.docx 08-Equipment Group.docx 02-Building Floors.docx 04-Business Space.docx 09-O2O Names and Codes.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



367.09 //0O2ri-gina/24l00F2-o4l0d6e3r//00B6D-IT/O0P/T10-1D_TX_v1__W/e2b0-



2/26/2026



472.57 //0O2ri-gina/24l00F2-o4l0d6e3r//00B6D-IT/O0P/T10-1D_TX_v1__W/e2b0-



2/26/2026



4.70 //O03ri-gina/24l00F2-o4l0d6e3r/0B/D0T2/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.71 //0O3ri-gina2/4l00F2-o4l0d6e3r/0B/D0T2/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.71 //O03ri-gina2/4l00F2-o4l0d6e3r/0B/D0T2/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.71 //O03ri-gina2/4l00F2-o4l0d6e3r/0B/D0T2/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.70 //O03ri-gina2/4l00F2-o4l0d6e3r/0B/D0T2/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.71 //0O3ri-gina2/4l00F2-o4l0d6e3r/0B/D0T2/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.74 //O03ri-gina2/4l00F2-o4l0d6e3r/0B/D0T2/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.70 //O03ri-gina/24l00F2-o4l0d6e3r/0B/D0T2/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.71 //0O3ri-gina/24l00F2-o4l0d6e3r/0B/D0T2/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.70 //0O3ri-gina2/4l00F2-o4l0d6e3r/0B/D0T2/0-P/10-1D_TX_v1__W/e2b0-



File Name



03-.docx



 01-



.docx



02-.docx



 01-Revit



.docx



 02-Revit



.docx



03-.docx



02-.docx



04-.docx



 01-AI



.docx



03-.docx



05-.docx



02-.docx



Translated Name



Type



MIME type



03-Power Supply and Distribution Special



application/vnd.openxmlformats-officedo



Delivery.docx



Word (.docx) cument.wordprocessingml.document



01-Relationship Query.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Manual Delivery Relationship.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-Revit Model Issues.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Revit Model Upload Log.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



03-Verification Task List.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Statistics on Deliverables.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



04-Checklist of Issues.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-AI Data Verification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo 03-Data Processing Before Release.docx Word (.docx) cument.wordprocessingml.document



05-Daily Operation and Maintenance Change Log.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Modify Business Implementation Time.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



4.79 //O03ri-gina2/4l00F2-o4l0d6e3r/0B/D0T3/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.71 //0O3ri-gina2/4l00F2-o4l0d6e3r/0B/D0T3/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.70 //0O3ri-gina/24l00F2-o4l0d6e3r/0B/D0T3/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.70 //O03ri-gina/24l00F2-o4l0d6e3r/0B/D0T1/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.70 //O03ri-gina/24l00F2-o4l0d6e3r/0B/D0T1/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



442.09 //0O3ri-gina/24l00F2-o4l0d6e3r/0B/D0T4/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.71 //0O3ri-gina2/4l00F2-o4l0d6e3r/0B/D0T4/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



637.80 //0O3ri-gina2/4l00F2-o4l0d6e3r/0B/D0T4/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.71 //O03ri-gina/24l00F2-o4l0d6e3r/0B/D0T4/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



621.83 //0O3ri-gina/24l00F2-o4l0d6e3r/0B/D0T5/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



455.60 //O03ri-gina/24l00F2-o4l0d6e3r/0B/D0T5/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



1,124.79 //0O3ri-gina2/4l00F2-o4l0d6e3r/0B/D0T5/0-P/10-1D_TX_v1__W/e2b0-



File Name



01-.docx



04-.docx



 03-



.docx



 01-IOT



.docx



 04-



.docx



02-.docx



 01- SKU.docx



 02- SZIFC.docx



 02- FAQ.docx



 01-



.docx



.docx



 03-



.docx



Translated Name



Type



MIME type



01-Initialize Transfer Dimensions.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



04-Operations and Maintenance Data Release.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



03-Debugging Complete.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-IoT Information Pre-delivery.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



04-Maintenance Work Order.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo 02-Import System Binding Point Table.docx Word (.docx) cument.wordprocessingml.document



01-Configure SKU.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Export SZIFC.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Online FAQ.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-Knowledge Base.docx Overview and Guide.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



03-Task Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



766.48 //0O3ri-gina/24l00F2-o4l0d6e3r/0B/D0T5/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



801.49 //0O3ri-gina/24l00F2-o4l0d6e3r/0B/D0T5/0-P/10-1D_TX_v1__W/e2b0-



2/26/2026



4.71 //O03ri-gina2/4l00F2-o4l0d6e3r/0B/D0T6/0-PI/1O0-1DT_TX_v1__W/e2b0-



2/26/2026



4.70 //0O3ri-gina/24l00F2-o4l0d6e3r/0B/D0T6/0-PI/1O0-1DT_TX_v1__W/e2b0-



2/26/2026



247.18 //O03ri-gina2/4l00F2-o4l0d6e3r/0B/D0T6/0-PI/1O0-1DT_TX_v1__W/e2b0-



2/26/2026



4.72 //O03ri-gina2/4l00F2-o4l0d6e3r/0B/D0T6/0-PI/1O0-1DT_TX_v1__W/e2b0-



2/26/2026



1,202.43 //0O4ri-gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



997.05 //O04ri-gina2/4l00F2-o4l0d6e3r/0BDT/0P/10-1D_TX_v1__W/e2b0-



2/26/2026



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



    20240630 /01_



_Web



 1,748.00 /05-



2/26/2026



  /Original Folder/BDTP



/20-



   /40-



/01-DTX_v1_



    20240630 /01_



_Web



 1,886.31 /05-



2/26/2026



7.76 /Origina2/4l00F2-o4l1d2e2r/5BDT/0P2-/20-



2/26/2026 2,816.05 //0O1ri-gina2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



File Name



Translated Name



 02-



.docx 02-Audit Management [Deprecated].docx



 01-



.docx



01-Version Management.docx



 01-Viewing Object Classes and Their



01-



.docx Information Points.docx



03-2.docx



03-Object Classes and Their Information Points 2.docx



05-.docx



05-Power Supply and Distribution Relationship Delivery.docx



04-.docx 06-2.docx 02-.docx



04-General Relationship Delivery.docx

06-Power Supply and Distribution Relationship Delivery 2.docx

02-Object Classes and Their Information Points.docx



01-.docx



01-Acceptance Standard Editor.docx



 02-



.docx



02-Main Map.docx



 01-SOP



.docx



01-SOP Editor.docx



 02-Relationship Diagram Template



02-



.docx Validation Editor.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



904.16 //O01ri-gina2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026



861.66 //0O1ri-gina/24l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 1,264.62 //O03ri-gina/24l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 2,513.06 //0O3ri-gina2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 2,014.45 //O03ri-gina/24l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 2,039.67 //O03ri-gina2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 2,012.73 //0O3ri-gina/24l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 2,471.34 //0O3ri-gina/24l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026



585.06 //0O6ri-gina2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026



3,431.45 //0O4ri-gSinOa/2P4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026



1,289.75 //O04ri-gSinOa2/P4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 1,955.07 //O05ri-gina2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



File Name



01-.docx



 02-



.docx



03-.docx



 01-



.docx



01-.docx



 01-IOT



.docx



 01-FAQ .docx



01-.docx



 01-O2O



.docx



 07-



.docx



04-.docx



05-.docx



03-.docx



Translated Name



Type



MIME type



01-Validation Rule Editor.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Dictionary Change.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



03-Service Scope View.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-Service Scope.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-Data Calculation Rule Editor.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-IoT Rules Editor.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-FAQ Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo 01-Equipment Object Delivery Method.docx Word (.docx) cument.wordprocessingml.document



01-O2O Naming Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



07-Change Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



04-Relationships Between Objects.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo 05-Objects can establish relationships.docx Word (.docx) cument.wordprocessingml.document



03-Object Class Contains Information Points.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026 2,618.96 //O05ri-gina/24l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 3,058.29 //O02ri-gina2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 3,356.55 //O02ri-gina/24l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 4,632.68 //O02ri-gina2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 4,746.01 //O07ri-gina2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026



6,783.11 //0O9ri-gIOinTa2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026



3,911.44 //0O8ri-gina2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 3,537.19 //1O0ri-gina2/4l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 5,663.61 //O11r-igina/24l00F2-o4l1d2e2r/5BDT/0P/20-1-BDTP/20-



2/26/2026 1,151.53 /Origina2/4l00F2-o4l1d2e2r/5BDT/0P/20-3-/20-



2/26/2026



411.06 /Origina2/4l00F2-o4l1d2e2r/5BDT/0P/20-3-/20-



2/26/2026 1,114.73 /Origina2/4l00F2-o4l1d2e2r/5BDT/0P/20-3-/20-



2/26/2026 1,337.30 /Origina2/4l00F2-o4l1d2e2r/5BDT/0P/20-3-/20-



File Name



 02-



.docx



 01-



.docx



01-.docx



 03-



.docx



02-.docx



 02-



.docx



01-.docx



.docx



.docx



.docx --25.01.

docx



.docx



.docx



.docx



Translated Name 02-Object Classes.docx 01-Knowledge Base.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-Label Category Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



03-Operation Log.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Tag Content Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



02-Product Definition.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



01-Business Line Registration.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Edge Side Box Function Description.docx Word (.docx) cument.wordprocessingml.document



Overview and Guide.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Relationship Diagram.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Work Calendar - Functional Specifications -



application/vnd.openxmlformats-officedo



Version 25.01.docx



Word (.docx) cument.wordprocessingml.document



Persistent Complement Function Description.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Overview and Guide.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Quantity of objects to be submitted.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026 2,070.21 /Origina/24l00F2-o4l1d2e2r/5BDT/0P/20-3-/20-



2/26/2026 1,205.35 /Origina/24l00F2-o4l1d2e2r/5BDT/0P/20-3-/20-



2/26/2026



540.43 /Origina/24l00F2-o4l1d2e2r/5BDT/0P/20-3-/06-/20-



2/26/2026 1,104.07 /Origina/24l00F2-o4l1d2e2r/5BDT/0P/20-3-/06-/20-



2/26/2026



994.35 /Origina/24l00F2-o4l1d2e2r/5BDT/0P/20-3-/06-/20-



2/26/2026 1,965.22 /Origina/24l00F2-o4l1d2e2r/5BDT/0P/20-2-/20-



2/26/2026



520.15 /Origina2/4l00F2-o4l1d2e2r/5BDT/0P/20-2-/20-



2/26/2026 2,660.05 /Origina/24l00F2-o4l0d6e3r/0BDT/0P3-/20-



2/26/2026



690.01 /O2ri0g2in4a/14l20F2-o5lder/BDT/0P4-/20-



2/26/2026



642.26 /O2ri0g2in4a/14l20F2-o5lder/BDT/0P4-/20-



2/26/2026



8.42 /Origina/24l00F2-o5l0d1e3r/0BDT/0P5-/20-



2/26/2026 7,252.39 /Origina2/4l00F2-o5l0d1e3r/0BDT/0P/5o-ps/20-



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    2/26/2026 8,533.27



20250930 /01_



_Web



2/26/2026



1,255.24 //O01ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



File Name



Translated Name



Type



MIME type



.docx



Project Data Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



application/vnd.openxmlformats-officedo Project Delivery Scope Configuration.docx Word (.docx) cument.wordprocessingml.document



.docx



Building Floors.docx



. Delivery Target Identification and



docx



Confirmation (Newly Launched).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Documentation details and delivery area.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Static Existing Information.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 O2O



.docx



O2O Naming Rules.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.

docx



Project Delivery Standards Management (Newly Launched).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Project delivery scope view.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Project Information.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Project Modeling Standards.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Delivery Shaft.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



1,397.97 //0O1ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



2,380.28 //0O1ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



829.52 //0O1ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



3,928.54 //O01ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



898.90 //0O1ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



3,805.92 //O01ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



856.06 //O01ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



6,143.15 //O01ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



628.56 //O01ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



903.46 //O01ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



2,142.89 //0O2ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



1,454.99 //O02ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



File Name



2.docx



.docx



.docx



Revit.docx



.docx



.docx .

docx



 Revit



.docx



.docx



.docx



.docx



.docx



Translated Name



Type



MIME type



Phase 2 Data Quality Check.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Deliver other partitions.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Drawing and Data Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Revit Model Whole Building Inspection.docx Word (.docx) cument.wordprocessingml.document



Stage Data Calculation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Decomposition Group Delivery (New Launch).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Inventory Target Data Processing (Newly



application/vnd.openxmlformats-officedo



Launched).docx



Word (.docx) cument.wordprocessingml.document



Revit Model Issues.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Third-party site management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Manually modify binding points.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Persistent data viewing.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Edge-side debugging.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



2,296.43 //0O2ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



2,207.42 //0O2ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



203.60 //0O2ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



416.25 //O02ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



2,137.52 //0O2ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



1,209.83 //O02ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



2,346.56 //0O2ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



2,283.49 //O02ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    20250930 /01_



_Web



 100.57 /08_IOT



2/26/2026



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    20250930 /01_



_Web



 218.07 /08_IOT



2/26/2026



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    20250930 /01_



_Web



 200.72 /08_IOT



2/26/2026



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    20250930 /01_



_Web



 1,001.68 /08_IOT



File Name

.docx 9.docx .docx .docx .docx .docx .docx .docx .docx .docx .docx .docx



Translated Name



Type



MIME type



Debug Target Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Phase 9 Data Quality Check.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Property Zoning Information for Delivery.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Delivery of electromechanical equipment information.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Global Data Quality Check.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Relationship Diagram Template Check.docx Word (.docx) cument.wordprocessingml.document



System generated.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Control Equipment Group Generation.docx Word (.docx) cument.wordprocessingml.document



Manually deliver virtual objects.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Data Release.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Explanation of Asset Ledger.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Delivery Control and Inspection.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    20250930 /01_



_Web



 322.05 /08_IOT



2/26/2026



197.00 //O09ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



2,190.27 //O09ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



2,755.38 //O09ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



800.09 //1O0ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



5,983.87 //1O0ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



2,370.77 //0O7ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



425.28 //0O7ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



2,267.85 //O07ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



202.39 //1O1r_igina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    20250930 /01_



_Web



 1,529.32 /11_



2/26/2026



2,316.03 //0O5ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



File Name

5.docx .docx 6.docx .docx 3.docx .docx .docx .docx -.

docx

.docx -.

docx

.docx



Translated Name



Type



MIME type



Phase 5 Data Quality Check.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Manual delivery relationship.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Phase 6 Data Quality Check.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Pipeline Section Engineering Data Processing.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Phase 3 Data Quality Check.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Horizontal Pipe Path Optimization.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Generation of horizontal and vertical pipe



application/vnd.openxmlformats-officedo



sections.docx



Word (.docx) cument.wordprocessingml.document



Overview and Guide.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Electromechanical forward piping



application/vnd.openxmlformats-officedo



verification - functional specifications.docx Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Civil Engineering Space Verification.docx Word (.docx) cument.wordprocessingml.document



Online Drawing Management - Function Specification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Power supply and distribution relationship



application/vnd.openxmlformats-officedo



delivery.docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



131.62 //0O5ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



1,334.22 //O06ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



196.67 //0O6ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



731.16 //0O3ri_gina2/4l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



203.40 //0O3ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



177.84 //0O3ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



2/26/2026



294.74 //O03ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-1D_TX_v2__W/e2b0-



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    2/26/2026 37,675.73



20250930 /02_



_Pad



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    20250930 /02_



_Pad



 2/26/2026 16,579.21 /02_



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    20250930 /02_



_Pad



 2/26/2026 24,745.58 /02_



2/26/2026



2,306.99 //O02ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-2D_TX_v2__Pa/2d0-



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    20250930 /02_



_Pad



 2/26/2026 11,822.21 /05_



File Name



Translated Name



.docx



-.docx



-.docx



 Revit



.docx



DTX.docx



 DTX-Web_ .docx



 DTX-PadApp_ .docx



.xlsx



Other Relationship Delivery.docx

Horizontal Pipe Delivery - Functional Specification.docx

Riser Delivery - Functional Specifications.docx

Revit Client.docx

DTX Capability Range Description.docx

DTX-Web Overview.docx

DTX-PadApp Overview.docx

Model Complexity Calculator.xlsx



 DTX-Revit



.docx DTX-Revit Client User Manual.docx



  Revit



How to switch Revit client .docx environments.docx



 DTX-Web_ .docx



DTX-Web_General Functions and Operations of Ledger Lists.docx



 DTX-Web_



.docx DTX-Web Archive Project Materials.docx



 DTX-Web_



.docx



DTX-Web_Planning and Research Path.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



4,098.60 //O06ri_gina/24l00F2-o5l0d9e3r/0BDT/0P/60-2D_TX_v2__Pa/2d0-



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    20250930 /02_



_Pad



 2/26/2026 27,204.68 /03_



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    20250930 /02_



_Pad



 2/26/2026 24,657.80 /03_



  /Original Folder/BDTP



/20-



   /40-



/06-DTX_v2_



    2/26/2026 7,642.00



20250930 /03_



_



2/26/2026



64.72 /Origina/4l0F-o2ld0e2r3/B0D40T/7P----/DTX/2_0-



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 1,201.48



20230407



/20/DTX_



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 3,233.94



20230407



/20/DTX_



2/26/2026



6.18 /Origina/4l0F-o2ld0e2r3/B0D40T/7P----/DTX/2_0-



2/26/2026 8,552.33 /Origina/4l0F-o2ld0e2r3/B0D40T/7P--/0--3_/DTX/2__0-



2/26/2026



60.51 /Origina/4l0F-o2ld0e2r3/B0D40T/7P--/0--3_/DTX/2__0-



2/26/2026



1,857.73 /_OWriegbina/4l0F-o2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



1,888.34 /_OWriegbina/4l/00F-1o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



576.87 /_OWriegbina/4l/00F-1o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



File Name



Translated Name



 DTX-Web_



.docx



DTX-Web_Survey Questionnaire Interview.docx



 DTX-Web_



.docx DTX-Web_Survey Results List.docx



 DTX-Web_



.docx



DTX-Web_Reverse Pipeline Generation.docx



 DTX-Web_Revit



.docx DTX-Web_Revit Model Issues.docx



 DTX-Web_ .docx



DTX-Web_Silos.docx



 DTX-Web_



.docx DTX-Web_Digital Delivery Name.docx



 DTX-Web_



.docx



DTX-Web_Information Point Calculation.docx



 DTX-Web_ .docx



DTX-Web System.docx



 DTX-Web_



.docx



DTX-Web_Device Group.docx



  DTX-Web_ .docx



O2O



DTX-Web_Device O2O Name and Local Code.docx



 DTX-Web_



.docx



DTX-Web_Main Function Area.docx



 DTX-Web_



.docx



DTX-Web_Project Information.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



532.09 /_OWriegbina/4l/00F-1o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



391.55 /_OWriegbina/4l/00F-1o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



400.32 /_OWriegbina/4l/00F-5o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 5,054.32 _/OWriegbina/4l/00F-5o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



968.46 /_OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



978.86 _/OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



257.95 _/OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 1,053.01 _/OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 1,372.77 /_OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 12,640.92 _/OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



501.37 /_OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 1,072.23 /_OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



File Name



 DTX-Web_



.docx



 DTX-Web_ .docx



 DTX-Web_ .docx



 DTX-Web_



.docx



 DTX-Web_



.docx



 DTX-Web_



.docx



 DTX-Web_



.docx



 DTX-Web_Revit



.



docx



 DTX-Web_



.docx



 DTX-Web_



.docx



 DTX-Web_



.docx



 DTX-Web_



.docx



Translated Name



Type



MIME type



DTX-Web_Business Space.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Relationships.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Device.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Building Floors.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Manual Delivery Relationship.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo DTX-Web Relationship Delivery Tool.docx Word (.docx) cument.wordprocessingml.document



DTX-Web System Diagram.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Revit Model Upload Log.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Deliverables Statistics.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Project Funding.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web Data Synchronization Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web Project Plan.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026 3,372.07 _/OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 1,459.94 _/OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 1,865.62 _/OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



863.40 _/OWriegbina/4l/00F-3o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 4,072.42 /_OWriegbina/4l/00F-4o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 4,645.55 _/OWriegbina/4l/00F-4o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



1,848.44 /_OWriegbina/4l/00F-6o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 1,075.88 /_OWriegbina/4l/00F-2o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



180.60 /_OWriegbina/4l/00F-2o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 1,181.54 _/OWriegbina/4l/00F-2o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 1,302.49 /_OWriegbina/4l/00F-2o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 3,238.65 /_OWriegbina/4l/00F-2o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



File Name



Translated Name



Type



MIME type



 DTX-Web_



.docx



DTX-Web_Delivery Scope.docx



DTX.-dWoecbx_



DTX-Web_Project Outcome Statistics [Deprecated].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Data Validation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



DTX-Web_Generate QR Code .docx Encoding.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Reporting Materials.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Phase Acceptance Sampling.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_IOT



.docx



application/vnd.openxmlformats-officedo DTX-Web_IoT Implementation Tools.docx Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web Gateway.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_ .docx



DTX-PadApp_Map Operation and General



application/vnd.openxmlformats-officedo



Function Description.docx



Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



DTX-PadApp_Offline Data.docx



 DTX-PadApp_



. DTX-PadApp_Power Supply and



docx



Distribution Relationship Delivery.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



DTX-PadApp_On-site Survey.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



269.35 _/OWriegbina/4l/00F-2o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 4,306.07 /_OWriegbina/4l/00F-2o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



520.52 _/OWriegbina/4l/00F-2o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 6,748.74 _/OWriegbina/4l/00F-2o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026 5,673.32 _/OWriegbina/4l/00F-2o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



1,903.03 /_OWriegbina/4l/00F-7o-2ld0e2r3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



6,697.41 _/OWriegbina/4l/00F-8o-2lId0Oe2Tr3/B0D40T/7P--/0--1_/DTX/2_0-



2/26/2026



1,439.18 /_OWriegbina/4l/00F-8o-2lId0Oe2Tr3/B0D40T/7P--/0--1_/DTX/2_0-



  /Original Folder/BDTP



     /40-



/



   20230407



 2/26/2026 93,114.64



---- /02_



/20/DTX_

_Pad



2/26/2026



3,882.12 /Origina/4l0F-o2ld0e2r3/B0D40T/7P--/0--2_/DTX/2__0P-ad



  /Original Folder/BDTP



     /40-



/



   20230407



 2/26/2026 15,536.29



---- /02_



/20/DTX_

_Pad



2/26/2026



2,205.07 /Origina/4l0F-o2ld0e2r3/B0D40T/7P--/0--2_/DTX/2__0P-ad



File Name



Translated Name



Type



MIME type



 DTX-PadApp_



.docx



DTX-PadApp_Mechanical and Electrical Verification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



application/vnd.openxmlformats-officedo DTX-PadApp_Relationship Surveying.docx Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



DTX-PadApp_Space Verification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_ .docx



DTX-Web Overview.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



DTX-PadApp_Space Verification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



DTX-PadApp_Mechanical and Electrical Verification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_ .docx



DTX-PadApp_Map Operation and General



application/vnd.openxmlformats-officedo



Function Description.docx



Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



application/vnd.openxmlformats-officedo DTX-PadApp_Relationship Surveying.docx Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



DTX-PadApp_Offline Data.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Building Floors.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Business Space.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



 DTX-Web_Revit



.



docx



DTX-Web_Project Funding.docx DTX-Web_Revit Model Upload Log.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Information Point Calculation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Manual Delivery Relationship.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



     /40-



/



   20230407



 2/26/2026 222,489.52



---- /02_



/20/DTX_

_Pad



  /Original Folder/BDTP



     /40-



/



   20230407



 2/26/2026 78,724.74



---- /02_



/20/DTX_

_Pad



  /Original Folder/BDTP



     /40-



/



   20230407



 2/26/2026 99,154.64



---- /02_



/20/DTX_

_Pad



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 1,199.97



20220929



/20/DTX_



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 82,797.86



20220929 /App



/20/DTX_



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 222,489.51



20220929 /App



/20/DTX_



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 88,307.39



20220929 /App



/20/DTX_



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 78,724.70



20220929 /App



/20/DTX_



   2/26/2026



/Original Folder/BDTP



/40-



/ ----



3,882.13



20220929 /App



/20/DTX_



2/26/2026



863.40 /Origina/4l0F-o2ld0e2r2/B0D92T/9P--/W--eb/DTX/2_0-



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 3,372.07



20220929 /Web



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,181.53



20220929 /Web



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,075.88



20220929 /Web



2/26/2026



257.95 /Origina/4l0F-o2ld0e2r2/B0D92T/9P--/W--eb/DTX/2_0-



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,675.88



20220929 /Web



File Name



Translated Name



 DTX-Web_ .docx



DTX-Web_Relationships.docx



 DTX-Web_



.docx



DTX-Web_Project Information.docx



 DTX-Web_ .docx



DTX-Web_Silos.docx



 DTX-Web_



.docx



DTX-Web Project Plan.docx



 DTX-Web_ .docx



DTX-Web_Device.docx



 DTX-Web_ .docx



DTX-Web System.docx



 DTX-Web_



.docx



DTX-Web_Delivery Scope.docx



 DTX-Web_



.docx



DTX-Web_Main Function Area.docx



 DTX-Web_



.docx



DTX-Web_Reverse Pipeline Generation.docx



 DTX-Web_Revit



.docx DTX-Web_Revit Model Issues.docx



 DTX-Web_



.docx



DTX-Web_Automatic Relationship Calculation.docx



 DTX-Web_ .docx



DTX-Web_General Functions and Operations of Ledger Lists.docx



 DTX-Web_



.docx DTX-Web_Digital Delivery Name.docx



 DTX-Web_



.docx



DTX-Web_Data Validation.docx



 DTX-Web_



.docx



DTX-Web Data Synchronization Management.docx



 DTX-Web_



.docx



DTX-Web_Project Outcomes Statistics.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,459.94



20220929 /Web



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,072.24



20220929 /Web



2/26/2026



968.46 /Origina/4l0F-o2ld0e2r2/B0D92T/9P--/W--eb/DTX/2_0-



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 3,238.64



20220929 /Web



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,865.62



20220929 /Web



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,053.02



20220929 /Web



2/26/2026



269.36 /Origina/4l0F-o2ld0e2r2/B0D92T/9P--/W--eb/DTX/2_0-



2/26/2026



501.37 /Origina/4l0F-o2ld0e2r2/B0D92T/9P--/W--eb/DTX/2_0-



2/26/2026



400.30 /Origina/4l0F-o2ld0e2r2/B0D92T/9P--/W--eb/DTX/2_0-



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 5,054.67



20220929 /Web



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,820.24



20220929 /Web



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,857.73



20220929 /Web



2/26/2026



978.86 /Origina/4l0F-o2ld0e2r2/B0D92T/9P--/W--eb/DTX/2_0-



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,818.65



20220929 /Web



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,302.50



20220929 /Web



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 4,306.08



20220929 /Web



File Name



Translated Name



Type



MIME type



 DTX-Web_



.docx



DTX-Web System Diagram.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Device Group.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Revit



How to switch Revit client .docx environments.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Revit



.docx DTX-Revit Client User Manual.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



   _ .docx



-



Copy_Verification Drawing Online



application/vnd.openxmlformats-officedo



Management - Function Specification.docx Word (.docx) cument.wordprocessingml.document



_.docx ._docx - App230131.

key

A23p0p131.key



Copy_Civil Engineering Space Verification.docx

Copy_Mechanical and Electrical Forward Piping Verification - Functional Specification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 App User Manual Screenshot (230131).key



App User Manual General Operation Instructions (230131).key







application/x-iwork-keynote-sffkey application/x-iwork-keynote-sffkey



  App User Manual Screenshot (Version



App



0929 .key 0929).key







application/x-iwork-keynote-sffkey



DTX.xmind



DTX Product User Manual Framework.xmind



 application/x-zip



-.key 0A9p2p9.key



Product User Manual - Xuejun.key

App User Manual - General Operation Instructions (Version 0929) .key



  App User Manual Screenshot (Version



App



0721 .key 0721).key



 DTX-Web_ .docx



DTX-Web Overview.docx



 DTX-PadApp_ .docx



DTX-PadApp Overview.docx







application/x-iwork-keynote-sffkey







application/x-iwork-keynote-sffkey







application/x-iwork-keynote-sffkey



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,848.44



20220929 /Web



  /Original Folder/BDTP



/20-



     /40-



/ ---- /DTX_



  2/26/2026 1,264.73



20220929 /Web



2/26/2026



60.51 /Origina/4l0F-o2ld0e2r2/B0D92T/9P--/--/DTX/2_0-



  /Original Folder/BDTP



     /40-



/ ----



   2/26/2026 8,552.32



20220929 /



/20/DTX_



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 2,306.99



20250830



/20/DTX_



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 24,745.58



20250830



/20/DTX_



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 29,109.72



20250830



/20/DTX_



2/26/2026 106,519.05 /Orig_ina/4l0F-older/BDT/P----/DTX/2_0-



2/26/2026 23,743.48 /Orig_ina/4l0F-older/BDT/P----/DTX/2_0-



2/26/2026 98,461.97 /Orig_ina/4l0F-older/BDT/P/2--02--2_/DTX/2_0-



2/26/2026



94.87 /Orig_ina/4l0F-older/BDT/P/2--02--2_/DTX/2_0-



2/26/2026 19,981.45 /Orig_ina/4l0F-older/BDT/P/2--02--2_/DTX/2_0-



2/26/2026 22,540.76 /Orig_ina/4l0F-older/BDT/P/2--02--2_/DTX/2_0-



2/26/2026 90,463.45 /Orig_ina/4l0F-older/BDT/P/2--02--2_/DTX/2_0-



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 1,202.90



230131



/20/DTX_



  /Original Folder/BDTP



     /40-



/ ----



  2/26/2026 3,233.42



230131



/20/DTX_



File Name

DTX.-dWoecbx_



Translated Name

DTX-Web_General Functions and Operations of Ledger Lists.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Acceptance Sampling.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web Project Plan.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Delivery Scope.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Project Funding.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX.-dWoecbx_



DTX-Web_Project Outcome Statistics [Deprecated].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_Revit



.



docx



DTX-Web_Revit Model Upload Log.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx DTX-Web_Deliverables Statistics.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web Data Synchronization Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Data Validation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



application/vnd.openxmlformats-officedo DTX-Web Relationship Delivery Tool.docx Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Manual Delivery Relationship.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



     /40-



/ ----



    2/26/2026 1,857.73



230131 /01-



/20/DTX_

_Web



2/26/2026



1,903.03 //0O7ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 3,238.65 //0O2ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



269.35 //O02ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 1,181.53 //O02ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 4,306.07 //0O2ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 1,075.88 //O02ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



180.59 //O02ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 1,302.50 //O02ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 3,103.59 //0O2ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 4,645.60 //0O4ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 1,675.89 //O04ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



File Name



 DTX-Web_



.docx



 DTX-Web_IOT



.docx



 DTX-Web_Revit



.docx



 DTX-Web_



.docx



 DTX-Web_ .docx



 DTX-Web_ .docx



 DTX-Web_ .docx



 DTX-Web_



.docx



 DTX-Web_ .docx



 DTX-Web_



.docx



 DTX-Web_



.docx



 DTX-Web_



.docx



Translated Name



Type



MIME type



DTX-Web Gateway.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo DTX-Web_IoT Implementation Tools.docx Word (.docx) cument.wordprocessingml.document



DTX-Web_Revit Model Issues.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Reverse Pipeline Generation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web System.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Device.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Relationships.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Business Space.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Silos.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Device Group.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Main Function Area.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX-Web_Building Floors.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



1,439.19 //O08ri-gIOinTa/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



6,697.42 //0O8ri-gIOinTa/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 5,054.32 //0O5ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



400.31 //0O5ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 1,053.03 //0O3ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 1,865.62 //0O3ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 1,459.94 //O03ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 3,372.07 //0O3ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



968.46 //O03ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 1,264.68 //0O3ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



501.37 //O03ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



863.40 //O03ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



File Name



Translated Name



Type



MIME type



  DTX-Web_ .docx



O2O



DTX-Web_Device O2O Name and Local Code.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Project Information.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx DTX-Web_Digital Delivery Name.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Information Point Calculation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx DTX-Web_Survey Results List.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web Archive Project Materials.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Planning and Research Path.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-Web_Survey Questionnaire Interview.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Web_



.docx



DTX-PadApp_.

docx



DTX-Web System Diagram.docx

DTX-PadApp_Power Supply and Distribution Relationship Delivery.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



application/vnd.openxmlformats-officedo DTX-PadApp_Relationship Surveying.docx Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



DTX-PadApp_Offline Data.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_ .docx



DTX-PadApp_Map Operation and General



application/vnd.openxmlformats-officedo



Function Description.docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



978.87 //O03ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026 1,072.24 //O03ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



978.86 //O03ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



257.95 //O03ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



391.55 //O01ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



1,888.37 //0O1ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



576.87 //0O1ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



532.08 //0O1ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



2/26/2026



1,848.44 //0O6ri-gina/4l0F-o2ld3e0r1/B3D1T/P/0--1---/DT_XW/2_e0b-



  /Original Folder/BDTP



     /40-



/ ----



    2/26/2026 15,536.29



230131 /02-



/20/DTX_

_Pad



  /Original Folder/BDTP



     /40-



/ ----



    2/26/2026 78,724.72



230131 /02-



/20/DTX_

_Pad



  /Original Folder/BDTP



     /40-



/ ----



    2/26/2026 3,882.13



230131 /02-



/20/DTX_

_Pad



  /Original Folder/BDTP



     /40-



/ ----



    2/26/2026 93,114.64



230131 /02-



/20/DTX_

_Pad



File Name



Translated Name



Type



MIME type



 DTX-PadApp_



.docx



DTX-PadApp_Mechanical and Electrical Verification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



DTX-PadApp_Space Verification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-PadApp_



.docx



DTX-PadApp_On-site Survey.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-Revit



.docx DTX-Revit Client User Manual.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Revit.docx



  v2.x_



-2026.xlsx



 804 .docx



-2023.xlsx



  v1.x_



-2026.xlsx



-2022.xlsx



.docx



v2.x_.docx



v1.x_.docx



DTX2.0_.xlsx



How to switch Revit client environments.docx Product v2.x Release Contents - 2026.xlsx Release 804.docx Product Release Contents - 2023.xlsx Product v1.x Release Contents - 2026.xlsx Product Release Contents - 2022.xlsx Configuration table update process.docx v2.x Feature Update Log.docx v1.x Feature Update Log.docx DTX2.0_Menu and Permission Details.xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



DTX1.0_.xlsx



application/vnd.openxmlformats-officedo DTX1.0_Menu and Permission Details.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



   W40-1. " " .docx



W40-1. Combining "Phase" Upgrade Menu



application/vnd.openxmlformats-officedo



Structure and Permissions.docx



Word (.docx) cument.wordprocessingml.document



 DTX-Web



DTX-Web Client Function Permission (1).xlsx Details (1).xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 DTX-Web



DTX-Web Client Function Permission .docx Details.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



     /40-



/ ----



    2/26/2026 222,489.51



230131 /02-



/20/DTX_

_Pad



  /Original Folder/BDTP



     /40-



/ ----



    2/26/2026 99,154.63



230131 /02-



/20/DTX_

_Pad



  /Original Folder/BDTP



     /40-



/ ----



    2/26/2026 2,205.08



230131 /02-



/20/DTX_

_Pad



2/26/2026 8,552.32 /Origina/4l0F-o2ld3e0r1/B3D1T/P/0--3---/DT_X/2_0-



2/26/2026



60.51 /Origina/4l0F-o2ld3e0r1/B3D1T/P/0--3---/DT_X/2_0-



2/26/2026



  /Original Folder/BDTP



/20-



  94.11



/20-



  /Original Folder/BDTP



/20-



  2/26/2026 3,177.52



/20-



  /Original Folder/BDTP



/20-



  2/26/2026 126.53



/20-



  /Original Folder/BDTP



/20-



  2/26/2026 156.23



/20-



  /Original Folder/BDTP



/20-



  2/26/2026 134.41



/20-



  /Original Folder/BDTP



/20-



  2/26/2026 1,486.22



/20-



2/26/2026



  /Original Folder/BDTP



/20-



   6.84



/20-



/Pad_App_



2/26/2026



  /Original Folder/BDTP



/20-



   8.41



/20-



/Pad_App_



2/26/2026



  /Original Folder/BDTP



/20-



  68.61



/30-



2/26/2026



148.80 /O/rDigTinXa/3l0F-older/BDT/DPTX1.0_/20-



2/26/2026



554.60 /O/rDigTinXa/3l0F-older/BDT/DPTX1.0_/20-



2/26/2026



24.74 /O/rDigTinXa/-3lW0F-eoblder/BDT/DPTX1.0_/20-



2/26/2026



8.82 /O/rDigTinXa/-3lW0F-eoblder/BDT/DPTX1.0_/20-



File Name



Translated Name



Type



MIME type



 DTX-Web



. DTX-Web Client Menu and Permission



xlsx



Details.xlsx



   .docx



"AI "



Briefing on the use of "AI-organized" original ledgers for Big Cube clients.docx



 Relationship Diagram (System Diagram) .docx Design Document.docx



  BDTP-



-



BDTP - Content Production Tools - Overall



v1.0.0.docx



Design v1.0.0.docx



  BDTP-



&



-v1.0.0.docx



BDTP - Data Platform & Data Center Convergence Solution - v1.0.0.docx



.docx -.docx



Data Service Technical Solution.docx

Developer Platform - Overall Architecture Design.docx



.docx BDTP--

-v1.0.0.docx

BDTP-.

docx

BDTP--

-v1.0.0.docx

BDTP--

-v1.1.0.docx

-.docx BDTP--

-v2.0.0.docx

AI_-_.docx .docx AI

_-_20260101.docx



Twin Control Architecture Solution.docx

BDTP-Data Service-Overall Design-v1.0.0.docx

BDTP File Service File Upload Solution.docx

BDTP - Digital Delivery Tool - Overall Design - v1.0.0.docx

BDTP - Digital Delivery Tool - Overall Design - v1.1.0.docx

Data Services - Persistent Computation.docx

BDTP-Data Service-Overall Design-v2.0.0.docx

AI Survey - Retrieving Electricity Price Data.docx

Research on Online Document Preview Technology.docx

Improving R&D Team Efficiency with AI Technology - 20260101.docx



.docx



Graph Database.docx



 RFID



Research on RFID Scanning Equipment .docx Interoperability Technology.docx



 20260116-coding



. 20260116-coding expired alternative



url



selection.url



  20230912-BDTP .docx



X



20230912-BDTP Service Convergence X



Platform Transformation Plan.docx



 20250317-Pad .xlsx



20250317-Pad Selection.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  /



text/x-url



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



145.69 /O/rDigTinXa/-3lW0F-eoblder/BDT/DPTX1.0_/20-



2/26/2026



  /Original Folder/BDTP



/20-



  6.79



/50-



  /Original Folder/BDTP



/30-



  2/26/2026 475.54



/00-



  /Original Folder/BDTP



/30-



  2/26/2026 378.87



/00-



  /Original Folder/BDTP



/30-



  2/26/2026 178.79



/00-



  /Original Folder/BDTP



/30-



  2/26/2026 1,017.21



/00-



  /Original Folder/BDTP



/30-



  2/26/2026 116.08



/00-



  /Original Folder/BDTP



/30-



  2/26/2026 788.48



/00-



  /Original Folder/BDTP



/30-



  2/26/2026 2,099.50



/00-



  /Original Folder/BDTP



/30-



  2/26/2026 140.97



/00-



  /Original Folder/BDTP



/30-



  2/26/2026 1,697.81



/00-



  /Original Folder/BDTP



/30-



  2/26/2026 2,012.34



/00-



  /Original Folder/BDTP



/30-



  2/26/2026 1,900.96



/00-



  /Original Folder/BDTP



/30-



  2/26/2026 646.14



/00-



2/26/2026



6.90 /Origina/0l0F-older/BDT/P/30-



2/26/2026



5.25 /Origina/0l0F-older/BDT/P/30-



2/26/2026



13.85 /Origina/0l0F-older/BDT/P/30-



  /Original Folder/BDTP



/30-



   2/26/2026 851.00



/00-



/



  /Original Folder/BDTP



/30-



   2/26/2026 3,484.48



/00-



/



2/26/2026



0.11 /Origina/0l0F-older/BDT/P/30-



  /Original Folder/BDTP



/30-



  2/27/2026 2,526.47



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  6.10



/90-



File Name



Translated Name



 20240118.docx



20240118 - Notes on Slow Optimization Design of Relational Computation.docx



 20260101-



. 20260101-Work Order Spatial Path



docx

2M0e2A6I0208.-url X-to.



Planning.docx 20260208 - MeAI Concept for Data Integration with the Physical World.url X Platform Related Technical Issues - for



docx



Sales.docx



 20231205-BDTP .docx



20231205-BDTP Internal and Public Beta Environment Splitting Plan.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  /



text/x-url



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



BDTP-.docx



20.2d4o0c7x15-



  20241122-DTX2.0 1.0 .docx



20.2d5o0c3x11-



   2024-12 DTX2.0



IT



.docx



20250901-rwd.



BDTP Internationalization Implementation



Scheme Analysis.docx



Word (.docx)



20240715-Data Service Interface Adjustment Plan.docx



Word (.docx)



20241122-DTX2.0 and 1.0 running simultaneously solution.docx



Word (.docx)



20250311-Data Service Optimization Review.docx



Word (.docx)



2024-December DTX2.0 On-site Delivery IT



Assurance Plan.docx



Word (.docx)



20250901-rwd Project-Based Table Splitting



application/vnd.openxmlformats-officedo cument.wordprocessingml.document

application/vnd.openxmlformats-officedo cument.wordprocessingml.document

application/vnd.openxmlformats-officedo cument.wordprocessingml.document

application/vnd.openxmlformats-officedo cument.wordprocessingml.document

application/vnd.openxmlformats-officedo cument.wordprocessingml.document

application/vnd.openxmlformats-officedo



docx

202411.2d2o-cBxDTP 20.2d5o1c2x15-  20241228-DTX2.0 .docx 20221115.x-lsx- BDTP-



Scheme.docx

20241122-BDTP Northbound Aggregation Interface Design Concept.docx

20251215 - Analysis of Deep Pagination Issues in Databases.docx

20241228-DTX2.0 Existing Issues Continuous Review.docx

20221115-Data Service General Interface-Plan Tracking Table.xlsx

BDTP - Interface Documentation



Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo



apifox.docx



Management Tool apifox.docx



 20240617.docx



20240617-Physical World Data Release Plan.docx



 20241121.xlsx



20241121 - Data Service Product List Review.xlsx



 20251111.docx



20251111-Private Environment Knowledge Transfer Needs Analysis.docx



 20220325-gateway .docx



20220325-gateway interface deployment and invocation.docx



Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DP-O2O



. DP-O2O Rule Generation Configuration



docx



Program Design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



   DP-



SQL



-20251208.docx



[Backup] DP - Exporting Knowledge SQL Script Programming - 20251208.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/30-



  2/27/2026 266.18



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  23.46



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  0.11



/90-



  /Original Folder/BDTP



/30-



  2/27/2026 11,603.74



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  65.79



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  59.07



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  80.31



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  26.06



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  6.50



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  37.25



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  8.30



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  10.80



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  10.13



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  43.17



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  58.64



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  81.25



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  85.58



/90-



  /Original Folder/BDTP



/30-



  2/27/2026 176.54



/90-



2/27/2026



  /Original Folder/BDTP



/30-



  7.07



/90-



  /Original Folder/BDTP



/30-



   2/26/2026 1,534.33



/10-



/



2/26/2026



10.01 /Origina/1l0F-older/BDT/P//30-



2/26/2026



8.03 /Origina/1l0F-older/BDT/P//30-



File Name

DP-SQL

-20251208.url



Translated Name

DP - Export Knowledge SQL Script Programming - 20251208.url



Type



  /



text/x-url



MIME type



1#.xlsx



Simulation Building 1 Data Requirements



application/vnd.openxmlformats-officedo



Table.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Digital Business Data Verification Rules.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Cooling Plant Control Test Record.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.docx



Controlling the Test Environment.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 1210



application/vnd.openxmlformats-officedo .xlsx Version 1210 Control Logic Test Cases.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



List of Control Points for Simulated Cooling



application/vnd.openxmlformats-officedo



Plant.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



-2024.xlsx 

-2024.xlsx



Brief Description of Data for Each Simulation Building - 2024.xlsx

Digital Delivery Key Deliverables 2024.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  Building #2 Relationship Details - Download



application/vnd.openxmlformats-officedo



2#



-



.xlsx and view.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



2#.xlsx



Data list for Building #2.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



1#-.xlsx



Static data for Building #1 - Relationship details.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



1#.xlsx



Simulation Building 1 Data List.xlsx



  1#



(



). Building 1 Dynamic Data List (Demand



xlsx



Plan).xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



1#.xlsx 

0701.xlsx



Building 1 model data list.xlsx

Digital Business Data Verification Rules 0701.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



0.11 /Origina/1l0F-older/BDT/P//30-



2/26/2026 2,103.97 /Origina/1l0F-older/BDT/P//30-



2/26/2026



390.72 /Origina/1l0F-older/BDT/P//30-



2/26/2026



269.83 /Origina/1l0F-older/BDT/P//30-



2/26/2026



827.90 /Origina/1l0F-older/BDT/P//30-



2/26/2026



53.27 /Origina/1l0F-older/BDT/P//30-



2/26/2026



34.08 /Origina/1l0F-older/BDT/P//30-



2/26/2026 4,240.43 /Origina/1l0F-older/BDT/P//30-



2/26/2026



16.12 /Origina/1l0F-older/BDT/P//30-



2/26/2026 54,196.87 /O/r2ig#ina/1l0F-older/BDT/P//30-



2/26/2026



112.99 /O/r2ig#ina/1l0F-older/BDT/P//30-



2/26/2026 17,154.33 /O/r1ig#ina/1l0F-older/BDT/P//30-



2/26/2026



81.78 /O/r1ig#ina/1l0F-older/BDT/P//30-



2/26/2026



15.50 /O/r1ig#ina/1l0F-older/BDT/P//30-



2/26/2026



593.35 /O/r1ig#ina/1l0F-older/BDT/P//30-



2/26/2026



136.06 /O/r1ig#ina/1l0F-older/BDT/P//30-



File Name



Translated Name



Type



MIME type



2023.xlsx



2023 Test Data Plan.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  1# -



Example of pipe direction in Building 1 excel.xlsx (Excel file).xlsx







Business Documentation Interface Design



-v1.0.docx



and Planning - v1.0.docx



-v1.0.docx



Business Documentation Programming v1.0.docx



 IoT Protocol Management Tool Program



IoT



.docx Design.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Object Class Introduction (without tags) -



application/vnd.openxmlformats-officedo



-



.xlsx Draft Version.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



 application/vnd.openxmlformats-officedo -20240529.xlsx Dictionary Users and Roles - 20240529.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Image link modification affects the following



application/vnd.openxmlformats-officedo



points. (xlsx)



Excel (.xlsx) cument.spreadsheetml.sheet



(3).xlsx



Untitled (3).xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



bcd.xlsx



application/vnd.openxmlformats-officedo Enter BCD service configuration table.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



(1).xlsx



Untitled(1).xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Information Point Data Type Mapping Table.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



5.10.docx



Data Dictionary 5.10 Requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx



Unitless Information Points.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



_.xlsx



Information Points_Relationships Missing



application/vnd.openxmlformats-officedo



Changes.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



 V5.0.4



.xlsx



V5.0.4 Information Point Types.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 application/vnd.openxmlformats-officedo .xlsx Physical World vs. Developer Platform.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



12.50 /O/r1ig#ina/1l0F-older/BDT/P//30-



2/26/2026



202.72 /O/r1ig#ina/1l0F-older/BDT/P//30-



2/26/2026



7.77 /Origina/1l0F-older/BDT/P//30-



2/26/2026 558.98 /Origina/1l0F-older/BDT/P//30-



2/26/2026



5.20 /Origina/1l0F-older/BDT/P//30-



2/26/2026



146.12 /Origina/1l0F-older/BDT/P//30-



2/26/2026



10.21 /Origina/1l0F-older/BDT/P//30-



2/26/2026



4.32 /Origina/1l0F-older/BDT/P//30-



2/26/2026



458.44 /Origina/1l0F-older/BDT/P//30-



2/26/2026



6.08 /Origina/1l0F-older/BDT/P//30-



2/26/2026 2,508.22 /Origina/1l0F-older/BDT/P//30-



2/26/2026



13.85 /Origina/1l0F-older/BDT/P//30-



2/26/2026



158.57 /Origina/1l0F-older/BDT/P//30-



2/26/2026 6,634.46 /Origina/1l0F-older/BDT/P//30-



2/26/2026



4.64 /Origina/1l0F-older/BDT/P//30-



2/26/2026



5.77 /Origina/1l0F-older/BDT/P//30-



2/26/2026



197.96 /Origina/1l0F-older/BDT/P//30-



File Name



Translated Name



Type



MIME type



.xlsx



Data type statistics table.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  5.0- wiki.docx -20240313.

docx

20.2d2o0c7x04-



Data Dictionary 5.0 - Interface wiki.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Data Dictionary Labels - 20240313 Design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



20220704-Dictionary Subscription Interface



application/vnd.openxmlformats-officedo



Documentation Design.docx



Word (.docx) cument.wordprocessingml.document



  v5.0.4 v5.0.5



Data type comparison between v5.0.4 and



application/vnd.openxmlformats-officedo



.xlsx v5.0.5.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



  .docx



+



Data Dictionary Restructuring Document



(Change Pool + Version).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-.xlsx .xlsxV5.4.5



Introduction to Object Classes - Draft Version.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Comparison between the dictionary version



application/vnd.openxmlformats-officedo



and the production tool version V5.4.5.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



(5).xlsx



Untitled (5).xlsx



  NULL



. Information points where data type and



xlsx



other attributes are NULL.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Asset Management Target Subscription Information.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



The unit lacks an English translation.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



(2).xlsx V5.0.3V5.0.4.d-ocx-



Untitled (2).xlsx

Data duplication issue in the Professional System - Device view of versions V5.0.3 and V5.0.4.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Draft version of information points not found



application/vnd.openxmlformats-officedo



.xlsx by the unit.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



System Equipment Statistics.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



13.29 /Origina/1l0F-older/BDT/P//30-



2/26/2026 2,492.44 /Origina/1l0F-older/BDT/P//30-



2/26/2026



10.26 /Origina/1l0F-older/BDT/P//30-



2/26/2026



5.75 /Origina/1l0F-older/BDT/P//30-



2/26/2026



233.43 /Origina/1l0F-older/BDT/P//30-



2/26/2026



259.71 /Origina/1l0F-older/BDT/P//30-



2/26/2026



164.99 /Origina/1l0F-older/BDT/P//30-



2/26/2026



44.07 /Origina/1l0F-older/BDT/P//30-



2/26/2026 1,121.13 /Origina/1l0F-older/BDT/P//30-



2/26/2026



69.64 /Origina/1l0F-older/BDT/P//30-



2/26/2026



10.64 /Origina/1l0F-older/BDT/P//30-



2/26/2026



3.62 /Origina/1l0F-older/BDT/P//30-



2/26/2026



8.79 /Origina/1l0F-older/BDT/P//30-



2/26/2026



522.65 /Origina/1l0F-older/BDT/P//30-



2/26/2026



107.89 /Origina/1l0F-older/BDT/P//30-



2/26/2026



11.32 /Origina/1l0F-older/BDT/P//30-



File Name



Translated Name



Type



MIME type



v5.0.5.xlsx



Added v5.0.5 change data.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx .xlsx



Modify the unit missing time constant .xlsx

The issue of duplicate information points after "general-purpose to special-purpose" conversion.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Information points about duplicate names in



application/vnd.openxmlformats-officedo



draft version.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Untitled.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.

docx

03-0.1docIoxT



Data Dictionary Business Usage



application/vnd.openxmlformats-officedo



Requirements Collection Document.docx Word (.docx) cument.wordprocessingml.document



Support for IoT requirements version 03-01,



data dictionary interface



application/vnd.openxmlformats-officedo



documentation.docx



Word (.docx) cument.wordprocessingml.document



.xlsx



Data dictionary interface.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Confirmed Relationship Information Points.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Changes to encoding.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.docx



Half-section diagram interface parameters.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx



Missing English confirmation information points.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.docx



Requirements document.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



[Requirement] Connecting with the Physical



application/vnd.openxmlformats-officedo



World.docx



Word (.docx) cument.wordprocessingml.document



merge.xlsx



Deleted merge change records.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



UAE Project Translation Issues.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



28.39 /Origina/1l0F-older/BDT/P//30-



2/26/2026



19.61 /Origina/1l0F-older/BDT/P//30-



2/26/2026



73.38 /Origina/1l0F-older/BDT/P//30-



2/26/2026



7.54 /Origina/1l0F-older/BDT/P//30-



2/26/2026



105.32 /Origina/1l0F-older/BDT/P//30-



2/26/2026 1,007.73 /Origina/1l0F-older/BDT/P//30-



2/26/2026



9.50 /Origina/1l0F-older/BDT/P//30-



2/26/2026



5.62 /Origina/1l0F-older/BDT/P//30-



2/26/2026



20.89 /Origina/1l0F-older/BDT/P//30-



2/26/2026



20.68 /Origina/1l0F-older/BDT/P//30-



2/26/2026



190.87 /Origina/1l0F-older/BDT/P//30-



2/26/2026



26.07 /Origina/1l0F-older/BDT/P//30-



2/26/2026



4.81 /Origina/1l0F-older/BDT/P//30-



2/26/2026



142.55 /Origina/1l0F-older/BDT/P//30-



2/26/2026



12.46 /Origina/1l0F-older/BDT/P//30-



2/26/2026



442.02 /Origina/1l0F-older/BDT/P//30-



File Name



  v5(1).0.4 v5.0.5



.



docx



Translated Name

Comparison of data types between v5(1).0.4 and v5.0.5.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 accd



.xlsx



accd information points.xlsx



  -



Dictionary Editing Tool - Change Log



-v1.0.docx



Programming - v1.0.docx



. Missing English name for the pending



xlsx



confirmation point.xlsx



  .docx



-20240313



Data Dictionary Tags - 20240313 Design Backup.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx



Information points changed from array to single number.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.md



Data Dictionary Interface Documentation.md



  /



text/markdown



(7).xlsx .docxtsf--dev



Untitled (7).xlsx

Data dictionary removal of TSF Deployment document - dev environment.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



v6.xlsx



v6 dictionary differences.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



(4).xlsx



Untitled (4).xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  Labels



. Modify Tencent Cloud container name and



application/vnd.openxmlformats-officedo



xlsx



labels (.xlsx file)



Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Information point location.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



(6).xlsx



Untitled (6).xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



General changes to specific inconsistencies.xlsx



  Relationship diagram - required query



-



-new.docx interface - new.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



4.50 /Origina/1l0F-older/BDT/P//30-



2/26/2026



32.19 /Origina/1l0F-older/BDT/P//30-



2/26/2026



21.95 /Origina/1l0F-older/BDT/P//30-



2/26/2026



75.98 /Origina/1l0F-older/BDT/P//30-



2/26/2026



7.42 /Origina/1l0F-older/BDT/P//30-



2/26/2026



10.70 /Origina/1l0F-older/BDT/P//30-



2/26/2026



101.54 /Origina/1l0F-older/BDT/P//30-



2/26/2026



2.98 /Origina/1l0F-older/BDT/P//30-



2/26/2026



5.51 /Origina/1l0F-older/BDT/P//30-



2/26/2026



95.97 /Origina/1l0F-older/BDT/P//30-



2/26/2026 1,439.85 /Origina/1l0F-older/BDT/P//30-



2/26/2026



3.62 /Origina/1l0F-older/BDT/P//30-



2/26/2026



4.79 /Origina/1l0F-older/BDT/P//30-



2/26/2026 3,501.18 /Origina/1l0F-older/BDT/P//30-



2/26/2026 1,537.49 /Origina/1l0F-older/BDT/P//30-



2/26/2026



11.47 /Origina/1l0F-older/BDT/P//30-



File Name



Translated Name



Type



MIME type



-.docx



Relationship Diagram - Interface Requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Relationship Diagram - Data View and



-



.docx Interface View.docx



   -



- . Relationship Diagram - Required Query



docx



Interfaces - Issues.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-.docx



Relationship diagram - required query interface.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Server-side design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Relationship Diagram Data Flow Analysis.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Web



.docx



Web Design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



System Diagram Development Environment.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx .docx



System Diagram Business Design.docx

Template-based automatic generation of system diagrams (patent documents).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Business Exception Settings.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



General Class Diagram.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx 20220228-DT.Xd-ocx 20.2d5o0c9x03- DTX1.0-.



Login security design.docx

20220228-DTX-Data Dictionary Changes Impact Scope Review.docx

20250903-Delivery Target Development and Design Review.docx

DTX1.0 - Asynchronous Task State



docx



Compensation Design.docx



 DTX1.0-



. DTX1.0 - Task Management Program



docx



Overview Design.docx



  ADM



. New ADM Delivery Scope Programming



docx

202311.0d8o-cRxCC DT.dXo1c.0x-



Overview.docx

20231108-RCC Calibration Content Retrieval Interface Definition.docx

DTX1.0 - QR Code Encoding and Generation Program Design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Tax meter development and design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX1.0.docx



DTX1.0 Programming Document.docx



 DTX2.0.docx



DTX2.0 - Data Monitoring, Verification, and Calculation Program Design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



10.43 /Origina/1l0F-older/BDT/P//30-



2/26/2026



5.70 /Origina/1l0F-older/BDT/P//30-



2/26/2026



7.70 /Origina/1l0F-older/BDT/P//30-



2/26/2026



12.75 /Origina/1l0F-older/BDT/P//30-



2/26/2026 395.03 /Origina/1l0F-older/BDT/P//30-



2/26/2026 644.47 /Origina/1l0F-older/BDT/P//30-



2/26/2026



9.27 /Origina/1l0F-older/BDT/P//30-



2/26/2026



9.18 /Origina/1l0F-older/BDT/P//30-



2/26/2026 111.72 /Origina/1l0F-older/BDT/P//30-



2/26/2026 235.42 /Origina/1l0F-older/BDT/P//30-



  /Original Folder/BDTP



/30-



   2/26/2026 102.12



/10-



/



2/26/2026



76.39 /Origina/1l0F-older/BDT/P/30-



2/26/2026



6.43 /Origina/1l0F-older/BDT/P/30-



2/26/2026



  /Original Folder/BDTP



/30-



  5.32



/10-



/DTX



  /Original Folder/BDTP



/30-



  2/26/2026 4,135.79



/10-



/DTX



2/26/2026



  /Original Folder/BDTP



/30-



  37.09



/10-



/DTX



  /Original Folder/BDTP



/30-



  2/26/2026 173.42



/10-



/DTX



2/26/2026



  /Original Folder/BDTP



/30-



  27.31



/10-



/DTX



2/26/2026



  /Original Folder/BDTP



/30-



  6.90



/10-



/DTX



2/26/2026



  /Original Folder/BDTP



/30-



  44.38



/10-



/DTX



  /Original Folder/BDTP



/30-



  2/26/2026 131.77



/10-



/DTX



  /Original Folder/BDTP



/30-



  2/26/2026 319.64



/10-



/DTX



  /Original Folder/BDTP



/30-



  2/26/2026 358.79



/10-



/DTX



File Name

.docx(HCC)



Translated Name

Automatic Relationship Calculation (HCC) Programming Document.docx



 DTX2.0-APP



.docx



ADMBOSS.



docx



DTX2.0-APP Offline Sync.docx

New ADM Integration with BOSS System Design.docx



 BOSS



.docx



BOSS Order Integration Interface Design.docx



  DTX1.0- BOSS



. DTX1.0 - Development Plan for Integrating



docx



with BOSS System.docx



.docx



Gateway Message Notification.docx



IOT.docx



IoT Operations and Maintenance Notifications.docx



 DTX1.0-Iot .docx



DTX1.0-IoT Interconnection Gateway and Interconnection Program Integration Solution.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



2-2.png



Offline upload 2-2.png



 (PNG) image/png



3.png



Offline upload 3.png



 (PNG) image/png



1.png



Offline upload 1.png



app-offline-upload-v2-wiki.docx app-offline-upload-v2-wiki.docx



 (PNG) image/png

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.png



Offline upload sequence diagram.png



 (PNG) image/png



2-1.png



Offline upload 2-1.png



. Forward and Reverse Delivery and



docx



Scheduled Task Programming.docx



 (PNG) image/png

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Overall Design for Data Release.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



1.0.docx



Data Release 1.0.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  -



. Three-day research - Archiving project data



application/vnd.openxmlformats-officedo



docx



program design.docx



Word (.docx) cument.wordprocessingml.document



 APP



.docx



.xlsx



APP On-site Survey.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Time complexity estimation for a single fluid



application/vnd.openxmlformats-officedo



network.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



 DTX2.0-



DTX2.0 - Fluid Piping Network .docx Programming.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX2.0-



DTX2.0 - Fluid Piping Network Data .xlsx Description.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/30-



  2/26/2026 343.40



/10-



/DTX



2/26/2026



  /Original Folder/BDTP



/30-



  411.62



/10-



/DTX



  /Original Folder/BDTP



/30-



   2/26/2026 186.99



/10-



/DTX/BOSS



2/26/2026



  /Original Folder/BDTP



/30-



   7.08



/10-



/DTX/BOSS



2/26/2026



  /Original Folder/BDTP



/30-



   52.12



/10-



/DTX/BOSS



2/26/2026



  /Original Folder/BDTP



/30-



   6.56



/10-



/DTX/IoT



2/26/2026



  /Original Folder/BDTP



/30-



   6.29



/10-



/DTX/IoT



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



  /Original Folder/BDTP



/30-



   155.80



/10-



/DTX/IoT



  /Original Folder/BDTP



/30-



   12.54



/10-



/DTX/APP



2.0



  /Original Folder/BDTP



/30-



   35.22



/10-



/DTX/APP



2.0



  /Original Folder/BDTP



/30-



   19.90



/10-



/DTX/APP



2.0



  /Original Folder/BDTP



/30-



   688.47



/10-



/DTX/APP



2.0



  /Original Folder/BDTP



/30-



   1,046.85



/10-



/DTX/APP



2.0



  /Original Folder/BDTP



/30-



   30.23



/10-



/DTX/APP



2.0



774.12 /Origina/1l0F-older/BDT/DPTX//30-



  /Original Folder/BDTP



/30-



   622.41



/10-



/DTX/



  /Original Folder/BDTP



/30-



   239.66



/10-



/DTX/



  /Original Folder/BDTP



/30-



   41.71



/10-



/DTX/



4.84 /Origina/1l0F-older/BDT/DPTX//30-



4.17 /Origina/1l0F-older/BDT/DPTX//30-



9.13 /Origina/1l0F-older/BDT/DPTX//30-



5.21 /Origina/1l0F-older/BDT/DPTX//30-



File Name



Translated Name



Type



MIME type



.xmind



Building water supply system.xmind



 application/x-zip



 20260113-



20260113-Data Service Data Volume



4AI.xlsx



Analysis 4AI.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  20260101-2025



AI . 20260101-2025 Online Issue AI



docx



Analysis.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 20260113-



20260113-Data Service Data Volume



4AI.zip



Analysis 4AI.zip



 (.zip) application/x-zip-compressed



  20231106- adm-middleware- 20231106-Go to adm-middleware-In-use



.xlsx



interface inventory.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  SA



. Simulated Annealing (SA) Algorithm Time



application/vnd.openxmlformats-officedo



docx



Complexity.docx



Word (.docx) cument.wordprocessingml.document



20251011-.xlsx20231025-.xlsx-



20251011-Physical World by Project Table Partitioning-Database Table Inventory.xlsx

20231025 - Dictionary Interface Compatibility - Northbound Usage Review.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 20250430-DTX



  &



.xlsx



20250430-DTX Engineering Data Sheet: Data Source & Usage Scenarios.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 20221107-APP .xmind



Data inventory related to APP offline data download (20221107).xmind



  20231012.docx



20231012-Dictionary Interface



-



Compatibility-Northbound Call



Collection.docx



 application/x-zip

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 20221027-DTX



. 20221027-DTX Table Data Classification



xlsx



and Review.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  20220726.xlsx



- 20220726-Physical World Interface Requirements-Northbound Service.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  20240807-



.xlsx



20240807 - Data Service Interface



- Adjustment - Knowledge Service Interface



application/vnd.openxmlformats-officedo



Review.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



 20240613 -CommonResult



.docx



20240613 - Data Service Interface Adjustment - CommonResult Usage Review.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/30-



   10.35



/10-



/DTX/



2/26/2026



7.62 /Origina/1l0F-older/BDT/P/30-



2/26/2026



11.93 /Origina/1l0F-older/BDT/P/30-



2/26/2026 549,424.00 /Origina/1l0F-older/BDT/P/30-



2/26/2026



8.56 /Origina/1l0F-older/BDT/P/30-



2/26/2026



21.73 /Origina/1l0F-older/BDT/P/30-



2/26/2026



18.98 /Origina/1l0F-older/BDT/P/30-



2/26/2026



10.68 /Origina/1l0F-older/BDT/P/30-



2/26/2026



46.18 /Origina/1l0F-older/BDT/P/30-



2/26/2026



15.18 /Origina/1l0F-older/BDT/P/30-



2/26/2026



109.11 /Origina/1l0F-older/BDT/P/30-



2/26/2026



12.16 /Origina/1l0F-older/BDT/P/30-



2/26/2026



5.68 /Origina/1l0F-older/BDT/P/30-



2/26/2026



46.23 /Origina/1l0F-o/l2d0e2r/4B0D7T1/P5-/30-



2/26/2026



5.38 /Origina/1l0F-o/l2d0e2r/4B0D7T1/P5-/30-



File Name



Translated Name



  20240807-



.xlsx



20240807-Data Service Interface - Adjustment-File Service Interface

Review.xlsx



Type



MIME type



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  20240829.xlsx



-DTX



20240829 - Forced Pagination Special



application/vnd.openxmlformats-officedo



Project - DTX Interface Status Review.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



-2D0T2X40724-.docx



20240724-Data Service Interface



application/vnd.openxmlformats-officedo



Adjustment-DTX Adaptation Solution.docx Word (.docx) cument.wordprocessingml.document



  20241122-



.xlsx



20241122-Data Service Interface - Adjustment-List of Service Modification

Interfaces.xlsx



 DTX-



.xlsx



DTX-Table Statistics.xlsx



  -MQ . Initiating Persistence Rule Instantiation -



docx



MQ Definition.docx



 DTX-APP



.xlsx



DTX-.xlsx



DTX-APP Offline Data.xlsx

DTX - Maintenance Configuration Information.xlsx



MQ.docx 2023M02Q25-.docx-



MQ Message Usage Log.docx

20230225-Physical World-Object and Relational Update MQ Definition.docx



2.0.xlsx



Problem Check 2.0.xlsx



 DTX2.0-



.xlsx



-.docx



DTX2.0 - Data Source Compilation.xlsx

Theme Service - Programming Documentation.docx



-.docx



File Services - Programming.docx



 20241126.docx



20241126 - Device Offline Diagnosis Push Work Order Program Design.docx



-.docx



Graph Database - Data Synchronization Solution.docx



-.docx



Importing Graph Data - Test Plan.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 dtp-electricity-server_ .docx



- dtp-electricity-server_deployment documentation-test environment.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



17.76 /Origina/1l0F-o/l2d0e2r/4B0D7T1/P5-/30-



2/26/2026



16.29 /Origina/1l0F-o/l2d0e2r/4B0D7T1/P5-/30-



2/26/2026



6.98 /Origina/1l0F-o/l2d0e2r/4B0D7T1/P5-/30-



2/26/2026



57.90 /Origina/1l0F-o/l2d0e2r/4B0D7T1/P5-/30-



2/26/2026



37.91 /Origina/1l0F-older/BDT/P/30-



2/26/2026



5.43 /Origina/1l0F-older/BDT/P/30-



2/26/2026



24.75 /Origina/1l0F-older/BDT/P/30-



2/26/2026



15.90 /Origina/1l0F-older/BDT/P/30-



2/26/2026



10.96 /Origina/1l0F-older/BDT/P/30-



2/26/2026



5.11 /Origina/1l0F-older/BDT/P/30-



  /Original Folder/BDTP



/30-



   2/26/2026 451.53



/10-



/



2/26/2026



30.94 /Origina/1l0F-older/BDT/P/30-



  /Original Folder/BDTP



/30-



   2/26/2026 776.63



/10-



/



  /Original Folder/BDTP



/30-



   2/26/2026 540.06



/10-



/



2/26/2026



49.29 /Origina/1l0F-older/BDT/P/30-



2/26/2026



7.31 /Origina/1l0F-older/BDT/P//30-



2/26/2026



5.75 /Origina/1l0F-older/BDT/P//30-



2/26/2026



174.33 /Origina/1l0F-older/BDT/P//30-



File Name



Translated Name



 dtp-carbon-duty-server_



 -



.docx



dtp-carbon-duty-server_deployment documentation-test environment.docx



 dtp-electricity-server_



-



.docx



dtp-electricity-server_deployment documentation-development environment.docx



 dtp-carbon-duty-server_



 -



.docx



dtp-carbon-duty-server_deployment documentation-development environment.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTP-.docx .docx .docx .docx .docx -.docx



DTP-based electricity price carbon factor programming.docx

Real-time Weather Interface.docx Weather Service Privatization Deployment Plan.docx

Photovoltaic Data Function.docx

Weather service pressure test results.docx Weather Service Restructuring - Technical Solution.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Weather service time zone modification plan.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  API_-_



Third-Party Weather API Comparison .xlsx Analysis.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Structured Typical Rules.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Typical Rules.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



AIM-IOT.xlsx



AIM-IOT Information Point Data Requirements.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx _AIM-IOT.

xlsx



Persistence rule proofing.xlsx

Copy_AIM-IOT Information Point Data Requirements.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



AIM-IOT.xlsx



AIM-IOT Information Point Data Requirements.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



6.39 /Origina/1l0F-older/BDT/P//30-



2/26/2026



174.22 /Origina/1l0F-older/BDT/P//30-



2/26/2026



6.40 /Origina/1l0F-older/BDT/P//30-



2/26/2026



15.65 /Origina/1l0F-older/BDT/P//30-



2/26/2026



59.47 /Origina/1l0F-older/BDT/P//30-



2/26/2026



7.94 /Origina/1l0F-older/BDT/P//30-



2/26/2026 296.45 /Origina/1l0F-older/BDT/P//30-



2/26/2026 112.21 /Origina/1l0F-older/BDT/P//30-



2/26/2026



94.81 /Origina/1l0F-older/BDT/P//30-



2/26/2026



5.68 /Origina/1l0F-older/BDT/P//3/0-



2/26/2026



5.40 /Origina/1l0F-older/BDT/P//3/0-



2/26/2026



69.40 /Origina/1l0F-older/BDT/P/IoT//30-



2/26/2026



63.02 /Origina/1l0F-older/BDT/P/IoT//30-



2/26/2026



22.01 /Origina/1l0F-older/BDT/P/IoT//30-



2/26/2026



16.74 /Origina/1l0F-older/BDT/P/IoT//30-



2/26/2026



19.44 /Origina/1l0F-older/BDT/P/IoT//30-



2/26/2026



21.00 /Origina//1l0F-older/BeDxcT/ePl /IoT//30-



File Name



Translated Name



.xlsx



Spatial Rules.xlsx



&.xlsx .xlsx



Elevator & Lighting Specialty.xlsx

Water Supply and Drainage Engineering.xlsx



-.xlsx



High Voltage - Cumulative Amount.xlsx



v1(1).xlsx



Air Conditioner v1(1).xlsx



 Persistent Computation Example (Direct .xls Sampling).xls



.xlsx



High Voltage.xlsx



.xls _-

-old.docx

.docx .xmind .xmind .xmind _.

docx

.xmind (1).xmind dtp-twin-2.0.

docx

1.1.docx .docx



Firefighting Specialty.xls Data Services - Twin Control Technology Solution - old.docx

Twin control process.docx

Control Unit Contents.xmind

Control logic definition.xmind

Control instance.xmind Data Services - Twin Control Technology Solution.docx

Untitled.xmind

Control logic definition (1).xmind Twin Service DTP-Twin-2.0 Setup Documentation.docx

Twin 1.1 Reconstructed Content.docx

Twin Computing Module.docx



Type



MIME type



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Excel (.xls) application/vnd.ms-excel

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Excel (.xls) application/vnd.ms-excel application/vnd.openxmlformats-officedo

Word (.docx) cument.wordprocessingml.document application/vnd.openxmlformats-officedo

Word (.docx) cument.wordprocessingml.document

 application/x-zip

 application/x-zip

 application/x-zip

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

 application/x-zip

 application/x-zip

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



10.63 /Origina//1l0F-older/BeDxcT/ePl /IoT//30-



2/26/2026



9.12 /Origina//1l0F-older/BeDxcT/ePl /IoT//30-



2/26/2026



12.78 /Origina//1l0F-older/BeDxcT/ePl /IoT//30-



2/26/2026



13.46 /Origina//1l0F-older/BeDxcT/ePl /IoT//30-



2/26/2026



108.28 /Origina//1l0F-older/BeDxcT/ePl /IoT//30-



2/26/2026



57.50 /Origina//1l0F-older/BeDxcT/ePl /IoT//30-



2/26/2026



210.84 /Origina//1l0F-older/BeDxcT/ePl /IoT//30-



2/26/2026



30.00 /Origina//1l0F-older/BeDxcT/ePl /IoT//30-



   2/26/2026



/Original Folder/BDTP



755.90



/10-



/



/30/IoT/



   2/26/2026



/Original Folder/BDTP



364.69



/10-



/



/30/IoT/



2/26/2026



8.12 /Origina/1l0F-older/BDT/P/IoT//30-



2/26/2026



7.16 /Origina/1l0F-older/BDT/P/IoT//30-



2/26/2026



9.33 /Origina/1l0F-older/BDT/P/IoT//30-



   2/26/2026



/Original Folder/BDTP



913.13



/10-



/



/30/IoT/



2/26/2026



7.11 /Origina/1l0F-older/BDT/P/IoT//30-



2/26/2026



7.94 /Origina/1l0F-older/BDT/P/IoT//30-



2/26/2026



9.19 /Origina/1l0F-older/BDT/P//30-



2/26/2026



5.87 /Origina/1l0F-older/BDT/P//30-



2/26/2026



69.63 /Origina/1l0F-older/BDT/P//30-



File Name



Translated Name



.xlsx



Twin Point Requirements.xlsx



  -



. Twin rule instantiation - Graph service



docx

--.



invocation scenario.docx Twin Service - Setup Documentation - Test



docx



Environment.docx



.docx



Subscription message content.docx



checklist.docx Twin data missing problem checklist.docx



 IFC 2024-05-21.docx dtp-twin-.docx --.

docx



IFC Upgrade 2024-05-21.docx

Twin Service DTP-Twin Setup Documentation.docx

Twin Service - Setup Documentation Development Environment.docx



.docx



Control Unit Instantiation.docx



Type



MIME type



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx -

-20260109.xlsx



Ice storage parameters.docx

Twin Rule Update - Series Chiller Unit 20260109.xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.docx



Intrusion Alarm Rules.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



2025-11-21.xlsx D.dDocCx



Twin rules update 2025-11-21.xlsx

Calculation Rules for Refrigeration Pumps and Cooling Pumps in Refrigeration Units Without DDC.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



.docx-



.docx 5.10-5.27.docx  



-20220220.docx



   STM



V1.0.0 3.7-3.21 .



docx



Middleware configuration requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Cooling Plant Start-up and Shutdown Protocol Interface Data Format Definition.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo New version of work calendar design.docx Word (.docx) cument.wordprocessingml.document



Work history lookup and future holiday schedules (May 10-27).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Typical Meteorological Year Programming -



application/vnd.openxmlformats-officedo



20220220.docx



Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo STM Work Calendar V1.0.0 (3.7-3.21).docx Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



6.20 /Origina/1l0F-older/BDT/P//30-



2/26/2026



8.15 /Origina/1l0F-older/BDT/P//30-



2/26/2026



94.61 /Origina/1l0F-older/BDT/P//30-



2/26/2026



6.87 /Origina/1l0F-older/BDT/P//30-



2/26/2026



6.22 /Origina/1l0F-older/BDT/P//30-



2/26/2026



4.70 /Origina/1l0F-older/BDT/P//30-



2/26/2026



11.52 /Origina/1l0F-older/BDT/P//30-



2/26/2026



94.44 /Origina/1l0F-older/BDT/P//30-



2/26/2026



4.70 /Origina/1l0F-older/BDT/P//30-



/Origina/1l 0F-older/BDT/P//30-



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



9.91 /V3

8.33 /Origina/1l0F-older/BDT/P//30-/ 5.70 /Origina/1l0F-older/BDT/P//30-/ 8.49 /Origina/1l0F-older/BDT/P//30-/ 8.17 /Origina/1l0F-older/BDT/P//30-/ 7.99 /Origina/1l0F-older/BDT/P//30-/



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



7.96 /Origina/1l0F-older/BDT/P//30- 1,134.92 /Origina/1l0F-older/BDT/P//30-

15.36 /Origina/1l0F-older/BDT/P//30- 9.46 /Origina/1l0F-older/BDT/P//30- 8.25 /Origina/1l0F-older/BDT/P//30-



File Name



  20240926.docx



V4.3.0-



.docxv4.3.0-



Translated Name

20240926-Work Calendar V4.3.0-Interface Description.docx

Work Calendar v4.3.0 - Workday Requirements Programming.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Modular computing framework.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Autonomous Operation Optimization Scheme.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



2.docx .

docx



Autonomous Operation Optimization Scheme 2.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Persistent data result difference comparison



application/vnd.openxmlformats-officedo



function.docx



Word (.docx) cument.wordprocessingml.document



.docx



Persistent Data Calculation Rules.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



--.docx



Persistence rule change recalculation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



--.docx



application/vnd.openxmlformats-officedo Data Services - Persistent Computing.docx Word (.docx) cument.wordprocessingml.document



.docx



Complement Programming.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Persistent Computation Logic Changes.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 A summary of various persistent computing



application/vnd.openxmlformats-officedo



.docx processes.docx



Word (.docx) cument.wordprocessingml.document



.docx



Complement rule technical solution design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Persistent Computational Data Subscription.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Persistent Computation Test Cases.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-web_ .docx



DTX-web Daily Report.docx



   1030 -



. Questionnaire Delivery System Version



docx

2025-0530.



1030 - Test Report.docx Online Issues Review for Version



docx



2025-0530.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



403.docx



403 Issue Review and Summary.docx



  app



--



. Summary of Online App Issues -- Data



docx

.docxyyyy-mm-dd_



Storage Problems.docx

[Template] yyyy-mm-dd_Upgrade Instructions Document.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx



Detailed scheduling template.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Project Schedule.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



6.06 /Origina/1l0F-older/BDT/P/4/30-



2/26/2026



5.47 /Origina/1l0F-older/BDT/P/4/30-



2/26/2026 242.68 /Origina/1l0F-older/BDT/P//30-



2/26/2026 342.06 /Origina/1l0F-older/BDT/P//30-



2/26/2026 366.83 /Origina/1l0F-older/BDT/P//30-



2/26/2026



6.60 /Origina/1l0F-older/BDT/P//30-



2/26/2026 109.66 /Origina/1l0F-older/BDT/P//30-



2/26/2026



6.57 /Origina/1l0F-older/BDT/P//30-



2/26/2026 2,196.47 /Origina/1l0F-older/BDT/P//30-



2/26/2026



6.87 /Origina/1l0F-older/BDT/P//30-



2/26/2026



5.69 /Origina/1l0F-older/BDT/P//30-



2/26/2026 1,039.98 /Origina/1l0F-older/BDT/P//30-



2/26/2026



6.23 /Origina/1l0F-older/BDT/P//30-



2/26/2026



6.63 /Origina/1l0F-older/BDT/P//30-



2/26/2026



6.30 /Origina/1l0F-older/BDT/P//30-



2/26/2026



6.09 /Origina/l Folder/BDTP/50-



2/26/2026



5.94 /Origina/l Folder/BDTP/50-



  /Original Folder/BDTP



/50-



   2/26/2026 6,887.25



/



/



2/26/2026



62.26 /Origina/l Folder/B/DTP/50-



2/26/2026



6.78 /Origina/l Folder/B/DTP/50-



2/26/2026



4.87 /Origina/l Folder/BDTP/50-



2/26/2026



9.30 /Origina/l Folder/BDTP/50-



2/26/2026



  /Original Folder/BDTP



/50-



  19.86



/



File Name

BDTP--

Checklist.xlsx

DT.xXls-xChecklist_



Translated Name

BDTP - Data Service - Checklist.xlsx DTX-Deployment Checklist - This table will not be updated afterward; please modify it based on the latest iteration.xlsx



Q1.xlsx



Q1 Quality Data.xlsx



Checklist.xlsx



Data service interface Checklist.xlsx



.xlsx



Quality Control Mechanism.xlsx



.xlsx



Quality Sampling Inspection Consensus Plan.xlsx



 (Template) Quality Monthly Report 20220101.docx 20220101.docx



 Quality spot check methods, content and .xlsx standards.xlsx



20220101-BDTP.docx



 BDTP&APM630



.



xlsx



Quality Weekly Report 20220101-BDTP.docx

BDTP & APM630 Market Launch Quality Management.xlsx



.docx 

20220101.docx

.docx



Quality Report (Template).docx

(Summary Template) Quality Monthly Report 20220101.docx

Quality Inspection Preparation Checklist.docx



Type



MIME type



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 11.24-11.30 .docx



BDTP: Project Progress Report (November



application/vnd.openxmlformats-officedo



24-30).docx



Word (.docx) cument.wordprocessingml.document



  BDTP 1.19-1.25



. BDTP: Project Progress Report (January



docx



19-25).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 8.18-8.24



. BDTP: Project Progress Report (August



docx



18-24).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



BDTP6.30-7.6.

docx



BDTP: Project Progress Report (June 30 -



application/vnd.openxmlformats-officedo



July 6).docx



Word (.docx) cument.wordprocessingml.document



  BDTP 7.21-7.27



. BDTP: Project Progress Report (July



docx



21-27).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



BDTP7.28-8.3.

docx



BDTP: Project Progress Report (July 28 August 3).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/50-



  49.65



/



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026

2/26/2026

2/26/2026

2/26/2026

2/26/2026

2/26/2026

2/26/2026



  /Original Folder/BDTP



/50-



  56.12



/



4.21 /Origina/l Folder/BDTP/50-



5.29 /Origina/l Folder/BDTP/50-



4.17 /Origina/l Folder/B/0D1T2P-/50-



56.27 /Origina/l Folder/B/0D1T2P-/50-



5.94 /Origina/l Folder/B/0D1T2P-/50-



5.70 /Origina/l Folder/B/0D1T2P-/50-



5.92 /Origina/l Folder/B/0D1T2P-/50-



6.46 /Origina/l Folder/B/0D1T2P-/50-



8.51 /Origina/l Folder/B/0D1T2P-/50-



6.36 /Origina/l Folder/B/0D1T2P-/50-



385.31 /Origina/l Folder/B/0D1T2P-/50-



284.77 /Origina/l Folder/B/BDDTTPP/50-



452.20 /Origina/l Folder/B/BDDTTPP/50-



527.89 /Origina/l Folder/B/BDDTTPP/50-



629.59 /Origina/l Folder/B/BDDTTPP/50-



555.51 /Origina/l Folder/B/BDDTTPP/50-



527.79 /Origina/l Folder/B/BDDTTPP/50-



File Name



Translated Name



Type



MIME type



  BDTP 2.10-2.16



. BDTP: Project Progress Report



docx



2.10-2.16.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 9.15-9.21



. BDTP: Project Progress Report (September



application/vnd.openxmlformats-officedo



docx



15-21).docx



Word (.docx) cument.wordprocessingml.document



  BDTP 10.13-10.19 .docx



BDTP: Project Progress Report (October 13-19).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 4.21-4.27



. BDTP: Project Progress Report (April



docx



21-27).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 3.10-3.16



. BDTP: Project Progress Report (March



docx



10-16).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 5.5-5.11



. BDTP: Project Progress Report



docx



5.5-5.11.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 6.9-6.15



. BDTP: Project Progress Report (June



docx



9-15).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 12.29-1.4



. BDTP: Project Progress Report



docx



12.29-1.4.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 10.7-10.12



. BDTP: Project Progress Report (October



docx



7-12).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



BDTP9.8-9.14.

docx



BDTP: Project Progress Report (September



application/vnd.openxmlformats-officedo



8-14).docx



Word (.docx) cument.wordprocessingml.document



  BDTP 4.7-4.13



. BDTP: Project Progress Report



docx



4.7-4.13.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 3.24-3.30



. BDTP: Project Progress Report (March



docx



24-30).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



BDTP3.3-3.9.

docx



BDTP: 3.3-3.9 Project Progress Report.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 8.4-8.10



. BDTP: Project Progress Report (August



docx



4-10).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 11.17-11.23 .docx



BDTP: Project Progress Report (November



application/vnd.openxmlformats-officedo



17-23).docx



Word (.docx) cument.wordprocessingml.document



  BDTP 11.3-11.9



. BDTP: Project Progress Report



docx



11.3-11.9.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026 1,462.12 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



528.14 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



287.30 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



512.73 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026 1,216.12 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



512.80 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



785.39 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



452.21 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



285.35 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



528.28 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



512.48 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026 1,217.39 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026 3,024.46 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



527.69 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



284.96 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



284.92 /Origina/l Folder/B/BDDTTPP/50-



File Name



Translated Name



Type



MIME type



  BDTP 5.19-5.25



. BDTP: Project Progress Report (May



docx



19-25).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 2.1-2.9 .docx



BDTP: 2.1-2.9 Project Progress Report (New Version).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 4.14-4.20



. BDTP: Project Progress Report (April



docx



14-20).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 5.12-5.18



. BDTP: Project Progress Report (May



docx



12-18).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 7.14-7.20



. BDTP: Project Progress Report (July



docx



14-20).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 9.22-9.28



. BDTP: Project Progress Report (September



application/vnd.openxmlformats-officedo



docx



22-28).docx



Word (.docx) cument.wordprocessingml.document



  BDTP 3.31-4.6



. BDTP: Project Progress Report



docx



3.31-4.6.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



BDTP6.2-6.8.

docx



BDTP: 6.2-6.8 Project Progress Report.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 8.25-8.31



. BDTP: Project Progress Report (August



docx



25-31).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 12.1-12.7



. BDTP: Project Progress Report



docx



12.1-12.7.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 7.7-7.13



. BDTP: Project Progress Report



docx



7.7-7.13.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 10.20-10.26 .docx



BDTP: Project Progress Report (October 20-26).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 6.23-6.29



. BDTP: Project Progress Report (June



docx



23-29).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Email Template.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 12.14-12.21 .docx



BDTP: Project Progress Report (December



application/vnd.openxmlformats-officedo



14-21).docx



Word (.docx) cument.wordprocessingml.document



  BDTP 12.22-12.28 .docx



BDTP: Project Progress Report (December



application/vnd.openxmlformats-officedo



22-28).docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



785.25 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



6.86 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



513.24 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



785.11 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



555.61 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



529.46 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



512.37 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



784.78 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



528.03 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



284.51 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



527.51 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



285.60 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



784.77 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



587.62 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



285.21 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



452.87 /Origina/l Folder/B/BDDTTPP/50-



File Name



Translated Name



Type



MIME type



  BDTP 1.5-1.11



. BDTP: Project Progress Report



docx



1.5-1.11.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



BDTP9.1-9.7.

docx



BDTP: Project Progress Report 9.1-9.7.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 2.24-3.2



. BDTP: 2.24-3.2 Project Progress



docx



Report.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 10.27-11.2



. BDTP: Project Progress Report (October 27



application/vnd.openxmlformats-officedo



docx



- November 2).docx



Word (.docx) cument.wordprocessingml.document



BDTP5.26-6.1.

docx



BDTP: Project Progress Report (May 26 June 1).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 8.11-8.17



. BDTP: Project Progress Report (August



docx



11-17).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 3.17-3.23



. BDTP: Project Progress Report (March



docx



17-23).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



BDTP2.1-2.9.

docx



BDTP: 2.1-2.9 Project Progress Report.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP 1.12-1.19



. BDTP: Project Progress Report



docx



1.12-1.19.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX2.0.xlsx



DTX2.0 pipeline test priority.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



DTX.docx



application/vnd.openxmlformats-officedo Summary of DTX Support Capabilities.docx Word (.docx) cument.wordprocessingml.document



X.docx X.

docx

BDTPX.

docx



X Platform Production Environment Interface Automation.docx

X Platform First Version Integration Testing Related Matters.docx

BDTP First Integration with X Platform Quality Summary.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 X Platform First Version Integration Test



X



Functionality Large-Scale Debugging



checklist.xlsx



Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



diff.docx



application/vnd.openxmlformats-officedo Interface diff implementation scheme.docx Word (.docx) cument.wordprocessingml.document



diff.docx APP.

xmind



Interface diff discussion notes.docx

Digital delivery business APP use cases.xmind



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

 application/x-zip



Change



Date Size(KB)



Description



2/26/2026



452.24 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



529.24 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026 1,463.58 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



285.23 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



785.06 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



529.20 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026 1,216.18 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



824.22 /Origina/l Folder/B/BDDTTPP/50-



2/26/2026



452.38 /Origina/l Folder/B/BDDTTPP/50-



  /Original Folder/BDTP



/50-



  2/26/2026 18,796.83



/



  /Original Folder/BDTP



/50-



  2/26/2026 2,707.91



/



2/26/2026



5.44 /Origina/l Folder/B/0D1T7P-X/50-



  /Original Folder/BDTP



/50-



   2/26/2026 1,084.98



/



/017-X



2/26/2026



9.11 /Origina/l Folder/B/0D1T7P-X/50-



2/26/2026 2/26/2026 2/26/2026 2/26/2026



31.42 /Origina/l Folder/B/0D1T7P-X/50-



  /Original Folder/BDTP



/50-



   636.20



/



/ diff



  /Original Folder/BDTP



/50-



   1,143.04



/



/ diff



  /Original Folder/BDTP



/50-



  257.81



/



File Name



Translated Name



.docx



Untitled.docx



   WEB .xmind



Digital Delivery Business Web-based Use _-_ Cases - Smoke Testing Standard

Edition.xmind



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 application/x-zip



   .xmind



WEB 421_-_



Digital Delivery Business Web Client 421_-_Test Version.xmind



 application/x-zip



   WEB 526_.xmind



Digital Delivery Business Web Client 526 Use Case Review Version.xmind



  WEB  228 .xmind



Summary of Web-based Use Cases for Digital Delivery Business (Version 228).xmind



 



application/x-zip application/x-zip



WEB

330.xmind



Digital delivery business web platform 330.xmind



 application/x-zip



   WEB 512_.xmind



Digital Delivery Business Web Client 512 Use Case Review Version.xmind



   _20250711



nacos



.docx



Copy_20250711: Nacos Configuration Adjustment Comparison Details.docx



  20250630



nacos



.docx



Version 20250630: Nacos Configuration Adjustment Comparison Details.docx



.docx



Zhuoguan is responsible for the functional organization.docx



.xlsx 2023Q4.

docx



Persistent Computation Multi-Project Information Compilation.xlsx

2023Q4 Delivered Software Usage Issue Log.docx



 Service monitoring alarm indicator .xlsx threshold list.xlsx



BDTP.xlsx



BDTP Environment Information Summary.xlsx



.xlsx DTX_

_v1.0.0_.pdf



Tool System Address Summary.xlsx

DTX_Digital Delivery Business Usage Guide_v1.0.0_.pdf



 application/x-zip

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 PDF



application/pdf



 DTX



.docx DTX Usability Testing Summary.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Data Service API Load Testing Strategy



API



.docx Consensus.docx



  BDTP .docx



Summary and Problem Analysis of BDTP Testing Solutions for Autonomous Products.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



4.50 /Origina/l Folder/B/DTP/50-



2/26/2026

2/26/2026

2/26/2026

2/26/2026

2/26/2026

2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026

2/26/2026

2/26/2026

2/26/2026



37.71 /Origina/l Folder/B/DTP/50-



336.67 //Oweribg-in4a/2l1Folder/B/DTP/50-



262.78 //Oweribg-in5a/2l6Folder/B/DTP/50-



143.94 //wOeribg-in2a/2l8Folder/B/DTP/50-



230.65 //Oweribg-in3a/3l0Folder/B/DTP/50-



297.61 //Oweribg-in5a/1l2Folder/B/DTP/50-



  /Original Folder/BDTP



/50-



  4,597.91



/



  /Original Folder/BDTP



/50-



  3,149.70



/



  /Original Folder/BDTP



/50-



  694.38



/



5.03 /Origina/l Folder/BDTP/50-



6.83 /Origina/l Folder/BDTP/50-



  /Original Folder/BDTP



/50-



  11.74



/



  /Original Folder/BDTP



/50-



  160.49



/



  /Original Folder/BDTP



/50-



  29.16



/



  /Original Folder/BDTP



/50-



  4,889.87



/



10.58 /Origina/l Folder/B/0D1T6P-DTX&/50-



7.72 /Origina/l Folder/B/0D1T6P-DTX&/50-



8.40 /Origina/l Folder/B/0D1T6P-DTX&/50-



File Name



Translated Name



Type



MIME type



API.xlsx



Data Service API Interface Scope.xlsx



  BDTP .url



Summary of BDTP testing solutions for autonomously operated products and problem analysis.



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  /



text/x-url



DTX.docx



DTX Usability Testing.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP



2024 .docx



BDTP Test Group 2024 Summary.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 BDTP2024Q2 .docx



  2024-Q3-BDTP



-



1728963898983.xlsx



BDTP2024Q2 Summary.docx

2024-Q3-BDTP Release Application Statistics 1728963898983.xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  2025 Q1.xlsx Online Issue Analysis 2025 Q1.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



2025

Q1_(1).xlsx



application/vnd.openxmlformats-officedo Online Problem Analysis 2025 Q1_(1).xlsx Excel (.xlsx) cument.spreadsheetml.sheet



  .xlsx



2024



Q1-Q4 Online Issue Analysis 2024 (Q1-Q4).xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  2024-Q4-BDTP



-



1736157944076.xlsx



2024-Q4-BDTP Release Application Statistics 1736157944076.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 coding .docx



Online coding problem classification criteria



application/vnd.openxmlformats-officedo



and processing procedures.docx



Word (.docx) cument.wordprocessingml.document



  2024-Q2-BDTP



-



1720406771874.xlsx



2024-Q2-BDTP Release Application Statistics 1720406771874.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  BDTP



2025Q3



application/vnd.openxmlformats-officedo .docx BDTP Test Group 2025 Q3 Summary.docx Word (.docx) cument.wordprocessingml.document



 2025



.docx



2026 2025 Test Team Work Summary and 2026



application/vnd.openxmlformats-officedo



Improvement Plan.docx



Word (.docx) cument.wordprocessingml.document



.xlsx



Online Problem Analysis.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 DTX1.0



.docx



DTX1.0 Quality Analysis.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



58.02 /Origina/l Folder/B/0D1T6P-DTX&/50-



2/26/2026



0.11 /Origina/l Folder/B/0D1T6P-DTX&/50-



2/26/2026



938.03 /Origina/l Folder/B/0D1T6P-DTX&/50-



2/26/2026



912.69 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



187.46 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



98.92 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



194.88 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



207.24 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



135.05 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



208.24 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



6.51 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



57.74 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



584.59 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



11.60 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



35.18 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



263.75 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



File Name



Translated Name



Type



MIME type



2024-Q2.xlsx



Online Issue Analysis 2024-Q2.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  BDTP



2025Q2



application/vnd.openxmlformats-officedo .docx BDTP Test Group 2025 Q2 Summary.docx Word (.docx) cument.wordprocessingml.document



DTX2.0.docx

DTX2.0.docx API.

docx



DTX2.0 Key Function Time Consumption Statistics.docx A Preliminary Exploration of the Time Consumption of Key Functions in DTX 2.0.docx

Summary of Data Service API Availability Load Testing.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



application/vnd.openxmlformats-officedo Persistent Data Query Load Testing.docx Word (.docx) cument.wordprocessingml.document



.docx .docxAPI



New Interface for Object and Route Query.docx

Data Service API Performance Testing Strategies and Cases.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Persistent Computation Interface.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Twin Interface Load Testing.docx



.

docx

2.0.xls-x1225-



Test results of old interfaces related to object query.docx

Version 2.0 - 1225 - Production Environment Regression Progress Statistics.xlsx



 DTX2.0-25-0530-

Checklist.xlsx



DTX2.0-25-0530-Launch Checklist.xlsx



 DTX2.0-25-0630-

Checklist.xlsx



DTX2.0-25-0630-Launch Checklist.xlsx



 DTX2.0-25-0830-

Checklist.xlsx



DTX2.0-25-0830-Launch Checklist.xlsx



 2.0



. Version 2.0 Pre-release Environment



xlsx



Regression Progress Statistics.xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



34.91 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



321.18 /O/rBigDinTa/Pl Folder/B/0D1T6P-&DTX&/50-



2/26/2026



  /Original Folder/BDTP



    /



/016-



 15.85 /DTX2.0



/50DTX&



2/26/2026



6.72 /O/rDigTinXa/2l.F0older/B/0D1T6P-DTX&/50-



2/26/2026



7.46 /O/rigina/l FolAdPerI/B/0D1T6P-DTX&/50-



2/26/2026 11,185.83 /O/rigina/l FolAdPerI/B/0D1T6P-DTX&/50-



2/26/2026 14,228.61 /O/rigina/l FolAdPerI/B/0D1T6P-DTX&/50-



2/26/2026



9.51 /O/rigina/l FolAdPerI/B/0D1T6P-DTX&/50-



2/26/2026



326.21 /O/rigina/l FolAdPerI/B/0D1T6P-DTX&/50-



2/26/2026 5,613.14 /O/rigina/l FolAdPerI/B/0D1T6P-DTX&/50-



2/26/2026 13,712.20 /O/rigina/l FolAdPerI/B/0D1T6P-DTX&/50-



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 209.14



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 488.88



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 491.01



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 490.31



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 222.03



/50Checklist



File Name



Translated Name



Type



MIME type



 DTX2.0-25-0430-

Checklist.xlsx



DTX2.0-25-0430-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 DTX2.0-26-0226-

Checklis.xlsx



application/vnd.openxmlformats-officedo DTX 2.0 - 26-0226 - Released Checklis.xlsx Excel (.xlsx) cument.spreadsheetml.sheet



 DTX2.0-25-0730-

Checklist.xlsx



DTX2.0-25-0730-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 DTX2.0-25-1130-

Checklist.xlsx



DTX2.0-25-1130-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  2.0 -0115.xlsx



Version 2.0-0115-Production Environment



application/vnd.openxmlformats-officedo



Regression Progress Statistics.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



 DTX2.0-25-1230-

Checklist.xlsx



DTX2.0-25-1230-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 DTX2.0-25-0228-

Checklist.xlsx



DTX2.0-25-0228-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 2.0



. Version 2.0 Production Environment



xlsx



Regression Progress Statistics.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 DTX2.0-25-0930-

Checklist.xlsx



DTX2.0-25-0930-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 DTX2.0-25-0327-

Checklist.xlsx

2.0.xls-x1130-



DTX2.0-25-0327-Launch Checklist.xlsx

Version 2.0 - 1130 - Production Environment Regression Progress Statistics.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 0804-DTX- Checklist.xlsx



0804-DTX-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 0830-DTX- Checklist.xlsx



0830-DTX-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 24-0830-DTX- Checklist.xlsx 24-0830-DTX-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 0130-DTX- Checklist.xlsx  DTX1.0-25-0930-

Checklist.xlsx



0130-DTX-Launch Checklist.xlsx DTX 1.0-25-0930-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 511.60



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 449.55



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 490.28



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 491.47



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 214.51



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 487.22



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 510.31



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 376.64



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 491.53



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 511.74



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX-2.0



 209.15



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 52.65



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 68.69



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 74.17



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 59.19



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 64.01



/50Checklist



File Name



Translated Name



 0730-DTX- Checklist.xlsx



0730-DTX-Launch Checklist.xlsx



 1230-DTX- Checklist.xlsx



1230-DTX-Launch Checklist.xlsx



 24-0630-DTX- Checklist.xlsx 24-0630-DTX-Launch Checklist.xlsx



 901-_DTX- Checklist.xlsx  DTX1.0-25-0228-

Checklist.xlsx



901-_DTX-Launch Checklist.xlsx DTX1.0-25-0228-Launch Checklist.xlsx



 0330-DTX- Checklist.xlsx  DTX1.0-25-1230-

Checklist.xlsx



0330-DTX-Launch Checklist.xlsx DTX1.0-25-1230-Launch Checklist.xlsx



 25-0115-DTX- Checklist.xlsx 25-0115-DTX-Launch Checklist.xlsx



 24-0530-DTX- Checklist.xlsx 24-0530-DTX-Launch Checklist.xlsx



 24-0930-DTX- Checklist.xlsx 24-0930-DTX-Launch Checklist.xlsx



 0430-DTX- Checklist.xlsx



0430-DTX-Launch Checklist.xlsx



 929-DTX- Checklist.xlsx



929-DTX-Launch Checklist.xlsx



 24-0330-DTX- Checklist.xlsx 24-0330-DTX-Launch Checklist.xlsx



 DTX1.0-25-0530-

Checklist.xlsx



DTX1.0-25-0530-Launch Checklist.xlsx



 0228-DTX- Checklist.xlsx



0228-DTX-Launch Checklist.xlsx



 24-0315-DTX- Checklist.xlsx 24-0315-DTX-Launch Checklist.xlsx



Type



MIME type



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 69.29



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 73.61



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 74.67



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 53.65



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 74.97



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 62.78



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 64.15



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 73.31



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 75.22



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 73.59



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 64.77



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 54.41



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 73.24



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 64.87



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 62.05



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 74.81



/50Checklist



File Name



Translated Name



Type



MIME type



 24-0430-DTX- Checklist.xlsx 24-0430-DTX-Launch Checklist.xlsx



 DTX1.0-25-0830-

Checklist.xlsx



DTX 1.0-25-0830-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 1030-DTX- Checklist(1).xlsx 1030-DTX-Launch Checklist(1).xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 1130-DTX- Checklist.xlsx  DTX1.0-25-0327-1

pad_7_pro-Checklist.xlsx

 DTX1.0-26-0226-

Checklist.xlsx



1130-DTX-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



DTX1.0-25-0327-1 Compatible with Xiaomi



application/vnd.openxmlformats-officedo



Pad_7_Pro - Checklist.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



DTX1.0-26-0226-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 915-DTX- Checklist.xlsx



915-DTX-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 24-1225-DTX- Checklist.xlsx 24-1225-DTX-Launch Checklist.xlsx



 DTX1.0-25-1230-

Checklist(1).xlsx



DTX1.0-25-1230-Launch Checklist(1).xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 24-0130-DTX- Checklist.xlsx 24-0130-DTX-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx



Untitled.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 0530-DTX- Checklist.xlsx



0530-DTX-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 1230-DTX- Checklist(1).xlsx 1230-DTX-Launch Checklist(1).xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 24-1130-DTX- Checklist.xlsx 24-1130-DTX-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



web.xlsx



Web-based functionality statistics.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 1030-DTX- Checklist.xlsx



1030-DTX-Launch Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 73.56



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 64.14



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 62.07



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 59.77



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 74.54



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 53.90



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 54.27



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 73.28



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 64.15



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 73.97



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 2.98



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 63.79



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 58.40



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 73.81



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 10.58



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 75.41



/50Checklist



File Name

 DTX1.0-25-0327-

Checklist.xlsx

 DTX1.0-25-0630-

Checklist.xlsx

1130-X-

Checklist.xlsx

 DTX1.0-25-0430-

Checklist.xlsx

 DTX1.0-25-1130-

Checklist.xlsx



Translated Name

DTX 1.0-25-0327-Launch Checklist.xlsx

DTX1.0-25-0630-Launch Checklist.xlsx 1130-X Platform - Test Environment Checklist.xlsx

DTX1.0-25-0430-Launch Checklist.xlsx

DTX1.0-25-1130-Launch Checklist.xlsx



 0630-DTX- Checklist.xlsx



0630-DTX-Launch Checklist.xlsx



 0930-DTX- Checklist.xlsx



0930-DTX-Launch Checklist.xlsx



 818_DTX- Checklist.xlsx



818_DTX-Launch Checklist.xlsx



 24-0515-DTX- Checklist.xlsx 24-0515-DTX-Launch Checklist.xlsx



 DTX1.0-25-0730-

Checklist.xlsx



DTX 1.0-25-0730-Launch Checklist.xlsx



 24-1030-DTX- Checklist.xlsx 24-1030-DTX-Launch Checklist.xlsx



 24-0730-DTX- Checklist.xlsx 24-0730-DTX-Launch Checklist.xlsx



.docx



Front-end deployment.docx



.docx

web.docx .docx



Backend Deployment.docx

Web front-end deployment training videos.docx Weather service production environment deployment.docx



Type



MIME type



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 74.55



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 64.48



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 74.06



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 74.54



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 64.12



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 68.78



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 68.97



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 53.77



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 73.98



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 64.22



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 73.70



/50Checklist



2/26/2026



  /Original Folder/BDTP



   /



/DTX1.0_



 74.19



/50Checklist



2/26/2026



620.09 /Origina/l Folder/B/cDoTdPing/50-



2/26/2026 1,044.42 /Origina/l Folder/B/cDoTdPing/50-



2/26/2026



4.71 /Origina/l Folder/B/cDoTdPing/50-



2/26/2026



20.08 /Origina/l Folder/B/BDOTSPS/50-



File Name



Translated Name



 01_BOSS



01_BOSS Production Environment .docx Deployment Survey.docx



  DTX_v1 _DTX_v2



. DTX_v1 Migration to DTX_v2 Project



docx



  DTX2.0- DTX1.0



.



Information.docx Summary of DTX 2.0 to DTX 1.0 migration



xlsx



issues.xlsx



 DTX2.0-



.xlsx



DTX2.0 - Data Source Compilation.xlsx



.xlsx



Twin Control Point Table Summary.xlsx



.xlsx -.docx



Control Logic Test Notes.xlsx

Ice Storage Control Layer - Test Report.docx



 IFC



.xlsx



IFC Issues Summary.xlsx



 jacoco



.docx



jacoco User Manual.docx



.docx



End-point standard logic test.docx



.xlsx BDTP-.

xlsx



Twin control use cases.xlsx

BDTP-Box Master/Slave Switchover Issue Log.xlsx



  X Platform Deployment Verification



X



SOP-418 .xlsx SOP-418 Baseline.xlsx



   X



DTX



.xlsx



SOP-



X Platform DTX Deployment Verification SOP - Process Introduction.xlsx



  X .xlsx



SOP-



X Platform Deployment Verification SOP Domestic Software Environment.xlsx



XSOP-



X Platform Deployment Verification SOP -



UAT-2024-0930.xlsx

XSOP-.



Mindray UAT - 2024-0930.xlsx X Platform Deployment Verification SOP -



xlsx



COSCO Shipping.xlsx



.docx



Mairui Architectural Segmentation.docx



X.docx



X Platform Private Deployment Verification.docx



Summary of Issues in COSCO Shipping



-DTX2.0_1130 Test Environment - DTX 2.0_1130



.xlsx



Version.xlsx



  X



SOP-



. X Platform Deployment Verification SOP -



xlsx



Modify Domain Name.xlsx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.txt



Half-section diagram.txt



 (.txt) text/plain



Change



Date Size(KB)



Description



2/26/2026



4.77 /Origina/l Folder/B/BDOTSPS/50-



2/26/2026



  /Original Folder/BDTP



/50-



   5.26



/



/DTX1.0 2.0



  /Original Folder/BDTP



/50-



   2/26/2026 16,741.87



/



/DTX1.0 2.0



2/26/2026



  /Original Folder/BDTP



/50-



   24.96



/



/DTX1.0 2.0



2/26/2026



97.18 /Origina/l Folder/B/IDFCTP/50-



2/26/2026



3.28 /Origina/l Folder/B/IDFCTP/50-



2/26/2026



8.34 /Origina/l Folder/B/IDFCTP/50-



2/26/2026



4.43 /Origina/l Folder/B/IDFCTP/50-



  /Original Folder/BDTP



/50-



   2/26/2026 204.82



/



/IFC



2/26/2026



11.29 /Origina/l Folder/B/IDFCTP/50-



  /Original Folder/BDTP



/50-



   2/26/2026 186.26



/



/IFC



2/26/2026



6.01 /Origina/l Folder/B/DTP/50-



2/26/2026 21,115.78 /Origina/l Folder/B/XDTP/50-



2/26/2026 19,242.11 /Origina/l Folder/B/XDTP/50-



2/26/2026 23,577.90 /Origina/l Folder/B/XDTP/50-



2/26/2026 26,596.85 /Origina/l Folder/B/XDTP/50-



2/26/2026 22,644.61 /Origina/l Folder/B/XDTP/50-



2/26/2026 877.83 /Origina/l Folder/B/XDTP/50-



2/26/2026 226.89 /Origina/l Folder/B/XDTP/50-



2/26/2026 5,574.60 /Origina/l Folder/B/XDTP/50-



2/26/2026 26,752.49 /Origina/l Folder/B/XDTP/50-



2/26/2026



1.47 /Origina/l Folder/B/DTP//50-



File Name



Translated Name



Type



MIME type



.xmind



Half-section test cases.xmind



 application/x-zip



.txt



Half-section construction data.txt



 (.txt) text/plain



 V5.0.10



Comparison of Dictionary Deployment .xlsx Issues in V5.0.10.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



   5.0.10 5.0.11 .xlsx



Test environment comparison between 5.0.10 and 5.0.11 without data inclusion.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



0302.xlsx



0302 Data Verification.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Checklist.xlsx



Data dictionary Checklist.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.docx



Environmental Information.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Automation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



V5.0.9.xlsx



Comparison of Dictionary Deployment Issues in V5.0.9.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 20230426



application/vnd.openxmlformats-officedo OKR.docx 20230426 Developer Platform OKR.docx Word (.docx) cument.wordprocessingml.document



 20220719-



20220719 - Data Dictionary Acceptance .xlsx Issues.xlsx



  V1.0



. Data Dictionary V1.0 Arrival Quality



docx



Summary.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Checklist-23-07-27.xlsx Data Dictionary Checklist-23-07-27.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



V5.0.8.xlsx &BDTP.-docx-



Comparison of Dictionary Deployment Issues in V5.0.8.xlsx

Quality Report: BDTP - Data Services Sanlitun Project & Twin Services.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Performance Test Plan.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



New version of twin records.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Schedule of matters related to autonomous



application/vnd.openxmlformats-officedo



operation.docx



Word (.docx) cument.wordprocessingml.document



 .xlsx



Test Environment (Box) Twin Control & IoT



&IoT Protocol Interconnection Test



application/vnd.openxmlformats-officedo



Preparation.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



.docx



application/vnd.openxmlformats-officedo Twin Service Functionality Summary.docx Word (.docx) cument.wordprocessingml.document



  .docx



Test Plan: Autonomous Business



-



Operations - Yushu Beijing Office



Building.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026 476.17 /Origina/l Folder/B/DTP//50-



2/26/2026



36.46 /Origina/l Folder/B/DTP//50-



2/26/2026 451.22 /Origina/l Folder/B/DTP//50-



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



2.98 /Origina/l Folder/B/DTP//50- 195.15 /Origina/l Folder/B/DTP//50- 301.99 /Origina/l Folder/B/DTP//50- 11.98 /Origina/l Folder/B/DTP//50-

5.73 /Origina/l Folder/B/DTP//50- 37.39 /Origina/l Folder/B/DTP//50- 6.04 /Origina/l Folder/B/DTP//50- 598.60 /Origina/l Folder/B/DTP//50- 6.92 /Origina/l Folder/B/DTP//50- 976.48 /Origina/l Folder/B/DTP//50- 18.90 /Origina/l Folder/B/DTP//50- 1,067.11 /Origina/l Folder/B/DTP&/50- 9.42 /Origina/l Folder/B/DTP&/50- 4.73 /Origina/l Folder/B/DTP&/50- 5.22 /Origina/l Folder/B/DTP&/50-



2/26/2026 2/26/2026 2/26/2026



1,877.52 /Origina/l Folder/B/DTP&/50- 1,837.48 /Origina/l Folder/B/DTP&/50-

7.69 /Origina/l Folder/B/DTP&/50-/



File Name



Translated Name



Type



MIME type



  BDTP .docx



Independent Operation of Specialized BDTP Unit Test Plan and Results.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP .docx



-v2.0 [Pang Zhiwei's Summary] BDTP Control v2.0 Function Overview.docx



.xlsx



Problem Log.xlsx



 IoT_



Summary of IoT Standard Protocol .docx Interoperability Tests.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



bacnetsimulator_4.0.18.exe



IoT.xlsx



.docx



iot.docx



 hub



.docx



.docx



.docx



bacnetsimulator_4.0.18.exe IoT Protocol Integration and Data Measurement.xlsx

Data synchronization test summary.docx

IoT Protocol Testing Sharing.docx

hub service test.docx

Twin testing records.docx Agent demonstration of the entire process.docx



 application/x-msdownload

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.url



End-point standard logic test.url



  /



text/x-url



.url



Persistence Testing Overview.url



  /



text/x-url



BCD.url

-.url



BCD.url

Persistence testing handover documents Yang Yu. url



/ /



text/x-url text/x-url



.url



Environmental Information.url



  /



text/x-url



&.docx



Relationship & Routing Interface Time Consumption Statistics.docx



   _ &



. Replica Relationship & Routing Interface



docx



Time Consumption Statistics.docx



RCC.xlsx



RCC Algorithm Test and Acceptance.xlsx



.docx



Three-wheel performance test.docx



. A record of the first round of testing



docx



(development environment).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026 1,487.97 /Origina/l Folder/B/DTP&/50-/



2/26/2026



737.74 /Origina/l Folder/B/DTP&/50-/



  /Original Folder/BDTP



/50-



   2/26/2026 416.51



/



/IOT



  /Original Folder/BDTP



/50-



   2/26/2026 292.30



/



/IOT



  /Original Folder/BDTP



/50-



   2/26/2026 6,467.47



/



/IOT



2/26/2026



6.56 /Origina/l Folder/B/IDOTTP/50-



  /Original Folder/BDTP



/50-



   2/26/2026 1,156.02



/



/IOT



  /Original Folder/BDTP



/50-



   2/26/2026 1,483.04



/



/IOT



  /Original Folder/BDTP



/50-



   2/26/2026 445.40



/



/IOT



2/26/2026



7.06 /Origina/l Folder/B/IDOTTP/50-



  /Original Folder/BDTP



/50-



   2/26/2026 149.00



/



/



2/26/2026



0.11 /Origina/l Folder/B/DTP/50-



2/26/2026



0.11 /Origina/l Folder/B/DTP/50-



2/26/2026



0.11 /Origina/l Folder/B/DTP/50-



2/26/2026



0.11 /Origina/l Folder/B/DTP/50-



2/26/2026



0.11 /Origina/l Folder/B/DTP/50-



2/26/2026 2,278.79 /Origina/l Folder/B/DTPAPI/&/50-



2/26/2026 3,064.20 /Origina/l Folder/B/DTPAPI/&/50-



  /Original Folder/BDTP



/50-



  2/26/2026 26,759.17



/



/rcc



2/26/2026 508.76 /Origina/l Folder/B/DTP/50-



2/26/2026 2,102.03 /Origina/l Folder/B/DTP/50-



File Name

01-.docx .docx .docx IoT_.xlsx .

xlsx

.xlsx- .docx _.doc"x--"



Translated Name



Type



MIME type



01-Persistence Testing Overview.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Second Round Testing (Test Environment).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Persistent Data Acceptance Procedures.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



IoT Special Verification Results_.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Summary of Blue Ocean Wind Persistence



application/vnd.openxmlformats-officedo



Calculation Acceptance Issues.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



Xiao Guo No. 2 - Hongkong Land Persistent Data Review.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Test Functionality Summary.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Calculation Loop and Load -- Adjusting the



Generation Range and Logic Test Report of



"Sensor Measurement



application/vnd.openxmlformats-officedo



Equipment_Load".docx



Word (.docx) cument.wordprocessingml.document



730.docx



Persistent Computation 730 Test Report.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



2023.7.15.

docx

.docxfor.doc2x023.7.15



Optimization of Persistent Computation (July 15, 2023).docx

Finding the shortest path from one starting point and multiple ending points - Test Report.docx

Persistent Computation Optimization (July 15, 2023) (for Asset Management Template).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



930.docx



Persistent Computation 930 Test Report.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



7.

docx



Persistent computing issues in July asset



application/vnd.openxmlformats-officedo



management acceptance.docx



Word (.docx) cument.wordprocessingml.document



  2.0



. Persistent Complement Logic 2.0 Test



docx



Report.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-

-0713.xlsx



Xiao Guo II - Rules for Successful Instance



application/vnd.openxmlformats-officedo



Execution - 0713.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



. Xiao Guo No. 2 persistence rule



xlsx



correctness check.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



-0713.xlsx



Complete Collection of Persistence Rules -



application/vnd.openxmlformats-officedo



0713.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



12.26 /Origina/l Folder/B/DTP/50-



2/26/2026 7,290.19 /Origina/l Folder/B/DTP/50-



2/26/2026 7,682.75 /Origina/l Folder/B/DTP/50-



2/26/2026 590.90 /Origina/l Folder/B/DTP/50-



2/26/2026 98,717.18 /Origina/l Folder/B/DTP/50-



2/26/2026 50,834.80 /Origina/l Folder/B/DTP/50-



2/26/2026 3,383.52 /Origina/l Folder/B/DTP/50-



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



320.50 /Origina/l Folder/B/DTP//50- 5.50 /Origina/l Folder/B/DTP//50-

1,244.14 /Origina/l Folder/B/DTP//50- 173.23 /Origina/l Folder/B/DTP//50-

5.59 /Origina/l Folder/B/DTP//50- 5.52 /Origina/l Folder/B/DTP//50- 5.58 /Origina/l Folder/B/DTP//50- 5.43 /Origina/l Folder/B/DTP//50- 3,454.58 /Origina/l Folder/B/DTP//50- 888.50 /Origina/l Folder/B/DTP//50- 3,529.36 /Origina/l Folder/B/DTP//50-



File Name



Translated Name



Type



MIME type



-

-0713.xlsx



Xiao Guo II - Rules for Successful Instantiation - 0713.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 .docx



Summary of the Correctness Check of Xiao



application/vnd.openxmlformats-officedo



Guo No. 2 Persistence Rule.docx



Word (.docx) cument.wordprocessingml.document



  -



. Xiao Guo II - Summary of Rules for No



docx



Successful Instances.docx



. Custom Image Version Pipeline User



docx



Guide.docx



. Custom image version pipeline usage



url



instructions. (url)



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  /



text/x-url



.docx



application/vnd.openxmlformats-officedo Test Environment Upgrade Operations.docx Word (.docx) cument.wordprocessingml.document



 MySQL



MySQL database parameter configuration



application/vnd.openxmlformats-officedo



.docx modification.docx



Word (.docx) cument.wordprocessingml.document



adm.docx



ADM service image upgrade.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Group data migration between environments.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 HBase



.docx



MySQL.



docx



HBase Operation Documentation.docx

MySQL Cloud Database Parameter Modification Record.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



MySQL.docx



MySQL Account and Permission Management.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 00_ADM



.docx



tyxm-20220125.docx



.xlsx



.xlsx



  BDTP .docx



OKR 1201~0330



24Q3.xlsx



24Q1.xlsx



BDTP-2024_Q2_OKR.docx



 BDTP



2023Q2_OKR.docx



00_ADM Environment Operation and Maintenance.docx

tyxm-20220125.docx

Automated Test Plan for Requirements.xlsx

Production Issues Log.xlsx BDTP R&D Department OKR (1201~0330).docx 24Q3 Quality Management Execution Form.xlsx 24Q1 Quality Management Execution Form.xlsx

BDTP-2024_Q2_OKR.docx

BDTP R&D Team 2023Q2_OKR.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



90.30 /Origina/l Folder/B/DTP//50-



2/26/2026



7.60 /Origina/l Folder/B/DTP//50-



2/26/2026



9.44 /Origina/l Folder/B/DTP//50-



  /Original Folder/BDTP



/50-



   2/26/2026 127.51



/



/



2/26/2026



0.11 /Origina/l Folder/B/DTP/50-



2/26/2026



5.04 /Origina/l Folder/B/DTP/50-



  /Original Folder/BDTP



/50-



   2/26/2026 277.76



/



/



  /Original Folder/BDTP



/50-



   2/26/2026 899.50



/



/



2/26/2026



5.25 /Origina/l Folder/B/DTP/50-



2/26/2026



5.29 /Origina/l Folder/B/DTP/50-



2/26/2026



5.51 /Origina/l Folder/B/DTP//50-



2/26/2026



55.83 /Origina/l Folder/B/DTP//50-



2/26/2026



5.52 /Origina/l Folder/B/DTP/00_ADM/50-



2/26/2026



4.63 /Origina/l Folder/B/DTP//50-



2/26/2026



7.59 /Origina/l Folder/B/DTP/50-



2/26/2026 122.45 /Origina/l Folder/B/DTP/50-



2/26/2026



10.94 /Origina/l Folder/B/DTP/50-



  /Original Folder/BDTP



/50-



   2/26/2026 1,601.91



/



/



  /Original Folder/BDTP



/50-



   2/26/2026 1,486.19



/



/



2/26/2026



7.27 /Origina/l Folder/B/DTP/50-



2/26/2026



14.01 /Origina/l Folder/B/DTP/50-



File Name



Translated Name



Type



MIME type



25Q2.xlsx



25Q2 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



23Q1.xlsx



23Q1 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  2026 OKR.docx



Test Group 2026 OKRs.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



25Q1.xlsx



25Q1 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



23Q2.xlsx



23Q2 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



24Q4.xlsx



24Q4 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



26Q1.xlsx



26Q1 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



25Q3.xlsx



25Q3 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



23Q3.xlsx



23Q3 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



22Q3.xlsx



22Q3 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



22Q2.xlsx



22Q2 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



22Q4.xlsx



22Q4 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



24Q2.xlsx



24Q2 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



23Q4.xlsx



23Q4 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



25Q4.xlsx



25Q4 Quality Management Execution Form.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



22Q1.xlsx



22Q1 Quality Management Execution Form.xlsx



  BDTP



OKR



 0401~0630 .docx



BDTP Product Group Phase 3 OKRs (0401~0630).docx



 DTX-V1.1.0



. DTX-V1.1.0 Non-Software Function Spot



docx



Check Conclusion.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX.docx



DTX Quality Review Preparation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  BDTP-



-0930 .docx



  BDTP_ _ShowCase_



_20221209.v1.xmind

.docx



application/vnd.openxmlformats-officedo BDTP-Physical World-Version 0930.docx Word (.docx) cument.wordprocessingml.document



 BDTP_Delivery_ShowCase_Outline_20221

209.v1.xmind



application/x-zip



Summary of High-Concurrency Scenarios



application/vnd.openxmlformats-officedo



(Replacing Performance).docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



76.44 /Origina/l Folder/B/DTP/50-



2/26/2026 103.36 /Origina/l Folder/B/DTP/50-



2/26/2026



6.38 /Origina/l Folder/B/DTP/50-



2/26/2026



76.89 /Origina/l Folder/B/DTP/50-



2/26/2026 109.37 /Origina/l Folder/B/DTP/50-



  /Original Folder/BDTP



/50-



   2/26/2026 1,612.04



/



/



2/26/2026



52.27 /Origina/l Folder/B/DTP/50-



2/26/2026



76.72 /Origina/l Folder/B/DTP/50-



  /Original Folder/BDTP



/50-



   2/26/2026 1,491.49



/



/



2/26/2026



97.53 /Origina/l Folder/B/DTP/50-



2/26/2026



44.34 /Origina/l Folder/B/DTP/50-



2/26/2026 111.56 /Origina/l Folder/B/DTP/50-



  /Original Folder/BDTP



/50-



   2/26/2026 1,488.85



/



/



  /Original Folder/BDTP



/50-



   2/26/2026 1,487.06



/



/



2/26/2026



70.86 /Origina/l Folder/B/DTP/50-



2/26/2026



54.33 /Origina/l Folder/B/DTP/50-



2/26/2026



7.79 /Origina/l Folder/B/DTP/50-



2/26/2026



  /Original Folder/BDTP



/50-



   58.94



/



/DTX-v1.1.0



  /Original Folder/BDTP



/50-



   2/26/2026 388.50



/



/DTX-v1.1.0



  /Original Folder/BDTP



/50-



   2/26/2026 1,123.55



/



/DTX-v1.1.0



  /Original Folder/BDTP



/50-



   2/26/2026 1,411.82



/



/DTX-v1.1.0



2/26/2026



  /Original Folder/BDTP



/50-



   5.88



/



/DTX-v1.1.0



File Name



Translated Name



Type



MIME type



 Persistent Computation Full Process .docx Demonstration Document.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Stakeholders.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX.xlsx



DTX Developer Stakeholders.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.docx .docx.url - saas(

dtx).docx



Summary of persistent data anomaly issues.docx

Calculation Rule Editor - Manually Write Text Types.docx.url

Physical world SaaS synchronization to private (without DTX).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  /



text/x-url



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Private project load recalculation requirements.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Mindray Online Problem Solutions.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  20230517-



rwd



  [ ].docx



20230517 - Analysis of RWD Service Downtime in Test Environment [Asset Management].docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 SDK .docx prod.docx-APM 20.2d2o0c7x26-



SDK Optimization.docx

Prod environment - APM API call timeout issue. (docx)

20220726 - Loss of JD.com Relationship in Production Environment.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



chec-klist.docx 



  mysql .docx



-20230426



Project instrument data lost.docx

Data Services - Checklist for Persistent or Twin Data Missing Issues.docx

MySQL Instance Index Optimization 20230426 Report.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Fluid Pipeline Network Project - Pipeline



_-_



.docx Routing.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



   1# IOT   2



.docx



Abnormal IoT Data Calculation Results for



- & Building #1 - Causes & Solutions (Phase



application/vnd.openxmlformats-officedo



2).docx



Word (.docx) cument.wordprocessingml.document



0204.url saas--



Troubleshooting Nanjing Yuhuatai 0204 issue.

SaaS Production Environment - Content



sql.docx



Production Tools - Slow SQL.docx



  qa .docx



QA Environment - Model Parsing and Relation Calculation Errors.docx



  /



text/x-url



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Nanjing Jianye District Problem Investigation.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026 1,205.85 /Origina/l Folder/B/DTP-/50-



2/26/2026



  /Original Folder/BDTP



/40-



 8.42



2/26/2026



  /Original Folder/BDTP



/40-



 23.69



  /Original Folder/BDTP



/40-



  2/26/2026 318.22



/



2/26/2026



0.11 /Origina/l Folder/BDTP/40-



2/26/2026



5.37 /Origina/l Folder/BDTP/40-



2/26/2026



5.76 /Origina/l Folder/BDTP/40-



  /Original Folder/BDTP



/40-



  2/26/2026 233.55



/



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



1,837.15 /Origina/l Folder/BDTP/40- 2,858.63 /Origina/l Folder/BDTP/40- 1,485.78 /Origina/l Folder/BDTP/40- 296.60 /Origina/l Folder/BDTP/40-

6.17 /Origina/l Folder/BDTP/40- 6.00 /Origina/l Folder/BDTP/40- 13.51 /Origina/l Folder/BDTP/40- 6.40 /Origina/l Folder/BDTP/40-



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



6.41 /Origina/l Folder/BDTP/40- 0.11 /Origina/l Folder/BDTP/40- 418.22 /Origina/l Folder/BDTP/40- 118.32 /Origina/l Folder/BDTP/40- 6.05 /Origina/l Folder/BDTP/40-



File Name



Translated Name



  HBase



. CVTE's HBase Data Migration



docx



Solution.docx



   -Compute AcatPid .md



End-of-line control - Compute and AcatPid parser.md



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  /



text/markdown



.docx



Persistence Rules Summary.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 2025-11-17_hbase



application/vnd.openxmlformats-officedo .docx 2025-11-17_hbase Anomaly Analysis.docx Word (.docx) cument.wordprocessingml.document



 saas-DTX2.0- sql.docx



saas-DTX2.0-slow SQL.docx



 2024-12-06_ .docx



2024-12-06_Production Environment Computing Engine Fault Report.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 IBMS_SDK .docx



IBMS_SDK Modification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Blue Ocean Wind - Reverse Pipeline



-



.docx Generation Problem.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Persistent Data Repair.docx



 2023-07-28_09_51



. Master-slave switchover occurred on



docx



2023-07-28_09_51.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-neo4j.docx



 20220916-DTX



.



docx



application/vnd.openxmlformats-officedo Relationship Graph - slow neo4j query.docx Word (.docx) cument.wordprocessingml.document



20220916-DTX Technical Issues Discussion.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



20220812-DTX_CodeReview.doc



x



20220812-DTX_CodeReview.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 DTX-



.docx



20220817-.



docx

Na.dcooscx  .



docx



DTX-File Migration.docx

20220817 - Data Service Deadlock Issue.docx

Applications are missing from the Nacos application list.docx

Nansha Project Modified Instrument Measurement Plan.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 220330



.xlsx



202206-.



docx



220330 Schedule.xlsx

202206-Developer Platform Work Schedule.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx 

-20251030.docx

.

docx



Work Calendar Service Overview.docx

Developer platform handover 20251030.docx

Handover of Weather, Geography, and Work Calendar Systems.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx



Non-planar diagram configuration.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



2/26/2026



6.70 /Origina/l Folder/BDTP/40-



2/26/2026



49.46 /Origina/l Folder/BDTP/40-



2/26/2026



59.12 /Origina/l Folder/BDTP/40-



  /Original Folder/BDTP



/40-



  2/26/2026 2,885.42



/



2/26/2026



6.40 /Origina/l Folder/BDTP/40-



  /Original Folder/BDTP



/40-



  2/26/2026 735.72



/



2/26/2026



5.91 /Origina/l Folder/BDTP/40-



2/26/2026



9.25 /Origina/l Folder/BDTP/40-



2/26/2026



6.97 /Origina/l Folder/BDTP/40-



  /Original Folder/BDTP



/40-



  2/26/2026 558.51



/



  /Original Folder/BDTP



/40-



  2/26/2026 250.35



/



2/26/2026



5.66 /Origina/l Folder/BDTP/40-



2/26/2026



4.90 /Origina/l Folder/BDTP/40-



2/26/2026



6.39 /Origina/l Folder/BDTP/40-



2/26/2026



6.75 /Origina/l Folder/BDTP/40-



  /Original Folder/BDTP



/40-



  2/26/2026 1,584.73



/



2/26/2026



7.00 /Origina/l Folder/BDTP/40-



2/26/2026



  /Original Folder/BDTP



/40-



  19.86



/



2/26/2026



9.79 /Origina/l Folder/BDTP/40-



  /Original Folder/BDTP



/40-



   2/26/2026 666.34



/



/



2/26/2026



5.75 /Origina/l Folder/B/DTP/40-



2/26/2026



6.20 /Origina/l Folder/B/DTP/40-



2/26/2026



14.42 /Origina/l Folder/B/DTP/40-



File Name



_20220513.xlsx



_20220606.xlsx



  20260225-



- -1.xlsx



  20260225-



- -2.xlsx



  20260225-



- -2.xlsx



20260225---.



xlsx



  20260225-



- -1.xlsx



Translated Name Summary of Issues Related to Space and Mechanical/Electrical Inspections (20220513.xlsx) Summary of Issues Related to Space and Mechanical/Electrical Inspections (20220606.xlsx) 20260225-Import Template-Requirements-1.xlsx

20260225-Import Template-Defect-2.xlsx 20260225-Import Template-Requirements-2.xlsx 20260225-Import Template-Requirements-Tasks.xlsx

20260225-Import Template-Defect-1.xlsx



Type



MIME type



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 20260225164619-



.xlsx 20260225164619 - Online Issues.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



  20260225150149- - .xlsx



20260225150149-Requirements-Complete.



application/vnd.openxmlformats-officedo



xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



 20260225150425- .xlsx



20260225150425-Task.xlsx



  20260225150149- .xlsx



20260225150149-Requirements-After deleting invalid requirements.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 20260225150534- .xlsx



20260225150534-Defect.xlsx



  input_mode .docx



The mapping between input_mode of information points and front-end components.docx



 IBMS



IBMS Custom Information Point Script .docx Example.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



data_jd.sql



data_jd.sql



  /



text/x-sql



data_jdkj.sql



data_jdkj.sql



  /



text/x-sql



data_shgh.sql



data_shgh.sql



  /



text/x-sql



data_lhf.sql



data_lhf.sql



  /



text/x-sql



Change Date Size(KB)



Description



    2/26/2026



/Original Folder/BDTP



605.32



/



/



/40/20200520



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



606.65 /Origina/l Folder/B/DTP/202006/4006-



  /Original Folder/BDTP



    1,086.24



/



/coding



/40TB



  /Original Folder/BDTP



    821.70



/



/coding



/40TB



  /Original Folder/BDTP



    106.01



/



/coding



/40TB



89.51 /Origina/l Folder/B/cDoTdPingTB/40-



  /Original Folder/BDTP



    1,025.68



/



/coding



/40TB



  /Original Folder/BDTP



    /



/coding



 767.95 /coding



/40TB



  /Original Folder/BDTP



    /



/coding



 1,141.51 /coding



/40TB



  /Original Folder/BDTP



    /



/coding



 119.61 /coding



/40TB



  /Original Folder/BDTP



    /



/coding



 1,954.76 /coding



/40TB



  /Original Folder/BDTP



    /



/coding



 3,187.79 /coding



/40TB



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



4.90 /Origina/l Folder/B/DTP/40- 8.95 /Origina/l Folder/B/DTP/40- 4.16 /Origina/l Folder/B/DTP//40-/ 4.17 /Origina/l Folder/B/DTP//40-/ 968.26 /Origina/l Folder/B/DTP//40-/ 4.16 /Origina/l Folder/B/DTP//40-/



File Name



Translated Name



data_xg.sql



data_xg.sql



data_shgh.sql



data_shgh.sql



data-v3.sql



data-v3.sql



data-v3.sql



data-v3.sql



data.sql

.docx



data.sql Untitled.docx



data-v4.sql



data-v4.sql



data.sql



data.sql



data.sql



  20221201-ADM &



.



docx



  20220722-BDTPfor



&



.docx



-Navicat.



docx



data.sql

20221201-ADM Code & Environment Inventory.docx

20220722-BDTPfor Asset Management Code & Environment Review.docx

Database Backup - Navicat User Manual.docx



Navicat.zip (BDTP).md



Navicat installer and key generator.zip

Interface Documentation Environment (BDTP).md



 ADM-



.docx



ADM-Test Environment.docx



 DTX-



.docx



DTX-Development Environment.docx



ADM-.md



ADM-Production Environment.md



.docx -BDTP.md



Tencent Cloud Middleware Link.docx

Tencent Cloud - Documentation Environment (BDTP).md



Type



MIME type



  /



text/x-sql



  /



text/x-sql



  /



text/x-sql



  /



text/x-sql



  /



text/x-sql



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  /



text/x-sql



  /



text/x-sql



  /



text/x-sql



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 (.zip) application/x-zip-compressed



  /



text/markdown



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  /



text/markdown



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  /



text/markdown



Change



Date Size(KB)



Description



2/26/2026 1,344.90 /Origina/l Folder/B/DTP//40-/



2/26/2026



764.47 /Origina/l Folder/B/DTP//40-/



/Origina/l Folder/B/DTP//40-



2/26/2026 12,850.61 /v3.1.18/dmp-rwd

/Origina/l Folder/B/DTP//40-



2/26/2026 2,426.53 /v3.1.18/dmp-dic

/Origina/l Folder/B/DTP//40-



2/26/2026 2,226.26 /v4.2.1/dmp-dic

/Origina/l Folder/B/DTP//40-



2/26/2026



4.49 /v4.2.1/dmp-dic

/Origina/l Folder/B/DTP//40-



2/26/2026 16,849.29 /v4.2.1/dmp-rwd

/Origina/l Folder/B/DTP//40-



2/26/2026 2,307.75 /v4.2.0/dmp-dic

/Origina/l Folder/B/DTP//40-



2/26/2026 16,546.56 /v4.2.0/dmp-rwd



  /Original Folder/BDTP



/40-



   2/26/2026 1,913.86



/



/ADMfor



2/26/2026



7.77 /Origina/l Folder/B/ADDTMPfor/40-



2/26/2026



  /Original Folder/BDTP



/40-



  867.53



/



/Navicat_Preminum



  /Original Folder/BDTP



/40-



  2/26/2026 70,492.31



/



/Navicat_Preminum



2/26/2026



2.08 /Origina/l Folder/BDTP/40-



2/26/2026



5.58 /Origina/l Folder/BDTP/40-



2/26/2026



7.02 /Origina/l Folder/BDTP/40-



2/26/2026



0.89 /Origina/l Folder/BDTP/40-



2/26/2026



5.44 /Origina/l Folder/BDTP/40-



2/26/2026



0.36 /Origina/l Folder/BDTP/40-



File Name



-.docx



 DTX-



.docx



Translated Name Alibaba Cloud - Production Environment.docx

DTX-Production Environment.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



ADM-.md



ADM - Pre-production Environment.md



 DTX-



.docx



2024-Q3.



docx

2024-Q4.



docx



DTX-Test Environment.docx

2024-Q3 Data Service Interface Demand Statistics.docx

2024-Q4 Data Service Interface Demand Statistics.docx



-25Q3.docx



Data Service Summary - 25Q3.docx



-25Q2.docx



Data Service Summary - 25Q2.docx



  -1207.url



[Meeting Minutes] Meeting on Relational Attributes and Persistence Applications 1207.url



  -



. Custom validation rule set - usage



url



instructions.url



 Data Service Demand Management [ing].docx Process [ing].docx



 BRSG-SS02-007-2026 .url



BRSG-SS02-007-2026 Standard Product Integration and Delivery Control Procedure.url



.docx



Product development iteration process standardization.docx



.docx



Peer Review Guidelines.docx



 MySQL



.docx



MySQL Specifications.docx



 BUG



.docx



BUG Classification Standards.docx



.docx



Data Dictionary Testing Process.docx



.docx 01-.pptx



Problem Review Template.docx

01-Research and Development Process Implementation.pptx



.docx .docx



Test Case Design and Specifications.docx

Organizational Process Improvement Overall Policy.docx



.docx



Data validation issue review.docx



  /



text/markdown



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  /



text/x-url



  /



text/x-url



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  /



text/x-url



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



6.81 /Origina/l Folder/BDTP/40-



2/26/2026



  /Original Folder/BDTP



/40-



  94.78



/



2/26/2026



0.92 /Origina/l Folder/BDTP/40-



  /Original Folder/BDTP



/40-



  2/26/2026 206.05



/



2/26/2026



  /Original Folder/BDTP



/10-



 5.35



/2024



2/26/2026



  /Original Folder/BDTP



/10-



 5.87



/2024



2/26/2026



  /Original Folder/BDTP



/10-



 6.58



/2025



2/26/2026



  /Original Folder/BDTP



/10-



 9.15



/2025



2/26/2026 2/26/2026 2/26/2026



0.11 /Origina/l Folder/BDTP/10-



0.11 /O/r9ig9in-alFolder/BDTP//



  /Original Folder/BDTP



/99-



  331.00



/10-



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



  /Original Folder/BDTP



/99-



  0.11



/10-



1,325.54 /Origina/1l0F-older//BDTP/99-



21.04 /Origina/1l0F-older//BDTP/99-



14.55 /Origina/1l0F-older//BDTP/99-



96.69 /Origina/1l0F-older//BDTP/99-



53.55 /Origina/1l0F-older//BDTP/99-



7.12 /Origina/1l0F-older//BDTP/99-



506.53 /Origina/1l0F-older//BDTP/99-



975.50 /Origina/1l0F-older//BDTP/99-



25.61 /Origina/1l0F-older//BDTP/99-



138.03 /Origina/1l0F-older//BDTP/99-



File Name



Translated Name



Type



MIME type



BDTP.docx



BDTP Release Application Usage Instructions.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 TB - Collaboration Tool User Guide -



TB-



-BDTP.url BDTP.url



  /



text/x-url



.docx



Performance Testing Specifications.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



maven.docx



Maven Version Management Guidelines.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



   Alibaba Taishan Edition Java Development



java



.pdf Manual.pdf



PDF



application/pdf



 BDTP-



.docx



BDTP-Development Specifications.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Exception and Log Specification Document.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



git.docx



Git branch management guidelines.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 hbase



.docx



-.



docx



hbase client connection.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Developer Platform - Front-end Deployment



application/vnd.openxmlformats-officedo



Operation Guide.docx



Word (.docx) cument.wordprocessingml.document



  Developer Platform Web Development



web



.docx Instructions.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Service Interface Changes and Refresh.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx .

docx



Server Deployment Operation Documentation.docx

Failed to build and push image repository.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



05----AD.dMocx



05-New Employee Onboarding-Quickly Familiarize Yourself with ADM Business (Old System - New Employees Can Skip This).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



04-.docx



04-Introduction to the Quality Technology



application/vnd.openxmlformats-officedo



Group.docx



Word (.docx) cument.wordprocessingml.document



 08-Application for Non-Business System



08-



.docx Account Permissions.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Quality Team Personnel Inventory.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 02-BDTP



02-BDTP Product R&D Personnel Business



application/vnd.openxmlformats-officedo



.docx Division.docx



Word (.docx) cument.wordprocessingml.document



 Self-management testing human resource



application/vnd.openxmlformats-officedo



.docx inventory.docx



Word (.docx) cument.wordprocessingml.document



  _  VPN



.docx



Copy_Optimization of Mobile Office Network and Instructions for Using Group VPN.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/99-



   2/26/2026 1,311.03



/10- /



2/26/2026



0.11 /Origina/2l0F-older//BDTP/99-



2/26/2026



  /Original Folder/BDTP



/99-



   13.43



/20- /



2/26/2026



  /Original Folder/BDTP



/99-



   36.70



/20- /



  /Original Folder/BDTP



/99-



   2/26/2026 1,486.30



/20- /



  /Original Folder/BDTP



/99-



   2/26/2026 193.99



/20- /



2/26/2026



  /Original Folder/BDTP



/99-



   19.66



/20- /



2/26/2026



  /Original Folder/BDTP



/99-



   45.43



/20- /



  /Original Folder/BDTP



/99-



    2/26/2026 112.23



/20- /



-



  /Original Folder/BDTP



/99-



    2/26/2026 2,612.74



/20- /



-



  /Original Folder/BDTP



/99-



    2/26/2026 719.04



/20- /



-



  /Original Folder/BDTP



/99-



     2/26/2026 2,541.24



/20- /



-/



  /Original Folder/BDTP



/99-



     2/26/2026 4,101.40



/20- /



-/



  /Original Folder/BDTP



/99-



     2/26/2026 2,027.28



/20- /



-/



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026

2/26/2026



7.28 /Origina/2l0F-older//BDTP-/99- 378.19 /Origina/2l0F-older//BDTP-/99- 433.36 /Origina/2l0F-older//BDTP-/99-

6.31 /Origina/2l0F-older//BDTP-/99- 341.99 /Origina/2l0F-older//BDTP-/99- 262.45 /Origina/2l0F-older//BDTP-/99- 705.17 /Origina/2l0F-older//BDTP-/99-



File Name



.xlsx



 09-DTX2.0--



.docx



 03-BDTP



.docx



_.docx



 01-



.docx



06-.d-DocTxX



.docx



Translated Name



Type



MIME type



Test Division of Labor.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



09-DTX2.0--Collecting Data.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



03-BDTP Annual Plan.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Copy_Testing the Integration Direction.docx Word (.docx) cument.wordprocessingml.document



01-Essential Reading for New Employees.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



06-New Employee Onboarding-DTX Business Process Demonstration (New System).docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Test docking direction.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



compare-dic.zip

.docx Revit.docx



compare-dic.zip

Performance Testing Tools.docx Revit Client Usage Reference Materials.docx



 (.zip) application/x-zip-compressed

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 hbaseCat



.doc



01-VPN.docx



hbaseCat usage instructions.doc 01-VPN.docx



Word (.doc) application/msword

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



HbaseCat-2.2.3.3.zip

coding.



docx



   &bug .docx



teambition



 skywalking



.docx



-.docx



DTX.docx



.docx



.docx



HBaseCat-2.2.3.3.zip



 (.zip) application/x-zip-compressed



Coding Project Collaborative Creation Requirements and Tasks.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Teambition, a project and bug management



application/vnd.openxmlformats-officedo



tool.docx



Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Skywalking Alarm Configuration Rules.docx Word (.docx) cument.wordprocessingml.document



Divine Spear - Project Introduction.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



DTX Function Usage Statistics and Monitoring.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Divine Spear User Manual.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Basic Environment Configuration.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 MeterSphere_SQL



. MeterSphere SQL Database



docx



Operations.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



7.95 /Origina/2l0F-older//BDTP-/99-



  /Original Folder/BDTP



/99-



    2/26/2026 3,498.95



/20- /



-



2/26/2026



4.85 /Origina/2l0F-older//BDTP-/99-



2/26/2026



11.22 /Origina/2l0F-older//BDTP-/99-



  /Original Folder/BDTP



/99-



    2/26/2026 3,765.47



/20- /



-



  /Original Folder/BDTP



/99-



    2/26/2026 1,162.50



/20- /



-



2/26/2026



8.19 /Origina/2l0F-older//BDTP-/99-



  /Original Folder/BDTP



/99-



    2/26/2026 25,713.91



/20- /



/



  /Original Folder/BDTP



/99-



    2/26/2026 1,622.79



/20- /



/



2/26/2026



4.68 /Origina/2l0F-older//BDTP//99-



2/26/2026 239.50 /Origina/2l0F-older//BDTP//99-



  /Original Folder/BDTP



/99-



    2/26/2026 1,180.79



/20- /



/



  /Original Folder/BDTP



/99-



    2/26/2026 94,288.44



/20- /



/



2/26/2026 830.27 /Origina/2l0F-older//BDTP//99-



  /Original Folder/BDTP



/99-



    2/26/2026 2,877.72



/20- /



/



2/26/2026



7.21 /Origina/2l0F-older//BDTP//99-



2/26/2026 620.38 /Origina/2l0F-older//BDTP//99-



  /Original Folder/BDTP



/99-



    2/26/2026 1,620.47



/20- /



/



2/26/2026 744.19 /Origina/2l0F-older//BDTP//99-



2/26/2026



4.76 /Origina/2l0F-older//BDTP//99-



  /Original Folder/BDTP



/99-



    /20- /



/



 2/26/2026 1,993.07 /MeterSphere



File Name



Translated Name



Type



MIME type



.xlsx



Automated online inspection problem log.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 metersphere



.xlsx



metersphere scheduled tasks.xlsx



 MeterSphere_ .docx



MeterSphere - One-Stop Continuous Testing Platform.docx



 Metersphere-chrome-plugin_ .docx



Metersphere-chrome-plugin usage.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 MeterSphere_



.docx



MeterSphere Usage Guidelines.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Metersphere .docx



Adding scheduled tasks and DingTalk



application/vnd.openxmlformats-officedo



message notifications to Metersphere.docx Word (.docx) cument.wordprocessingml.document



 MeterSphere



.docx



ADMADM.xlsx



MeterSphere usage scripts.docx

ADM Interface Automation Task Decomposition (Deprecated, old version ADM under maintenance).xlsx



&

-22Q4.xlsx



Automated Single Interface & Inspection Coverage - 22Q4.xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.docx



Automated Grading Strategies and Standards.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  _BDTP .docx



Copy_BDTP Data Service Interface Test Task.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



BDTP.

docx



BDTP Data Service Interface Test Task.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-22Q2.xlsx



Automated Scene Coverage - 22Q2.xlsx



 OLAP



.docx



JTS-Polygon.



docx



 Coding+TSF



.docx



OLAP Framework Research.docx

JTS-Polygon Display Tool Usage Instructions.docx

Coding+TSF Deployment Instructions Document.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/99-



    /20- /



/



 5.29 /MeterSphere



2/26/2026



  /Original Folder/BDTP



/99-



    /20- /



/



 16.32 /MeterSphere



  /Original Folder/BDTP



/99-



    /20- /



/



 2/26/2026 10,752.81 /MeterSphere



  /Original Folder/BDTP



/99-



    /20- /



/



 2/26/2026 2,304.90 /MeterSphere



  /Original Folder/BDTP



/99-



    /20- /



/



 2/26/2026 1,957.90 /MeterSphere



2/26/2026



  /Original Folder/BDTP



/99-



    /20- /



/



 960.19 /MeterSphere



2/26/2026



  /Original Folder/BDTP



/99-



    /20- /



/



 6.28 /MeterSphere



2/26/2026



  /Original Folder/BDTP



/99-



    /20- /



/



  5.64 /MeterSphere /MeterSphere



2/26/2026



  /Original Folder/BDTP



/99-



    /20- /



/



  40.24 /MeterSphere /MeterSphere



2/26/2026



  /Original Folder/BDTP



/99-



    /20- /



/



  4.96 /MeterSphere /MeterSphere



2/26/2026



  /Original Folder/BDTP



/99-



    /20- /



/



  /MeterSphere /MeterSphere



 6.36 /BDTP



2/26/2026



  /Original Folder/BDTP



/99-



    /20- /



/



  /MeterSphere /MeterSphere



 8.20 /BDTP



  /Original Folder/BDTP



/99-



    /20- /



/



  /MeterSphere /MeterSphere



2/26/2026 2/26/2026 2/26/2026 2/26/2026



36.13 /DTX

185.36 /Origina/3l0F-older//BDTP/99- 280.04 /Origina/3l0F-older//BDTP/99- 1,818.25 /Origina/3l0F-older//BDTP/99-



File Name



Translated Name



Elasticsearch.pptx



Elasticsearch.pptx



 20250226-BDTP .docx



20250226-BDTP Data Service Interface Usage Training.docx



 Flink



.docx



  Agentic_Coding _-Qoder.pdf



BDTP-pom.



docx



.docx



Flink Big Data Learning.docx

Alibaba Agentic Coding Practice Solution Qoder.pdf

BDTP-Code POM Version Upgrade Guide.docx

No-Model Location Map Function Description.docx



Type



MIME type



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 PDF



application/pdf



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



OpenFeign.pdf



OpenFeign.pdf



 Jacoco



.docx



.pptx



  MySQL



_for_



 Paas .docx



2+0221019-.+mp4



.xlsx



Jacoco User Manual.docx

System Diagram Template Tool Usage Instructions.pptx

MySQL Tuning Guide for Tencent Cloud PaaS Platform.docx

20221019 - Data Service + Persistent Computing + Theme Service Design Exchange.mp4

Simulation Project Delivery Verification Standards.xlsx



 BIM-IBMS_



.docx



BIM-IBMS Basic Knowledge.docx



 01-



.docx



01-Terminology Introduction.docx



 PDF



application/pdf



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 video/mp4

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document





_20220218.pptx



 SQL



.docx



.docx



Web.docx



.docx



DevOps.pptx



 charles



.docx



"""".docx



Yushu Digital Twin Strategy Promotion_20220218.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



Introduction to SQL Optimization.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Tencent Cloud Environment Usage.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Exploring Performance Testing in Web Front-Ends.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Data Dictionary Upgrade Test Plan.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo DevOps-based API Automated Testing.pptx PPT (.pptx) cument.presentationml.presentation



Charles packet capture tool configuration.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



application/vnd.openxmlformats-officedo How to understand "cloud" and "edge".docx Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/99-



   2/26/2026 2,424.53



/30- /



2/26/2026



5.04 /Origina/3l0F-older//BDTP/99-



  /Original Folder/BDTP



/99-



   2/26/2026 1,019.20



/30- /



  /Original Folder/BDTP



/99-



   2/26/2026 8,483.15



/30- /



  /Original Folder/BDTP



/99-



   2/26/2026 1,261.65



/30- /



2/26/2026



5.59 /Origina/3l0F-older//BDTP/99-



  /Original Folder/BDTP



/99-



   2/26/2026 886.60



/30- /



  /Original Folder/BDTP



/99-



   2/26/2026 261.56



/30- /



2/26/2026



67.78 /Origina/3l0F-older//BDTP/99-



  /Original Folder/BDTP



/99-



   2/26/2026 1,150.47



/30- /



  /Original Folder/BDTP



/99-



   2/26/2026 501,704.00



/30- /



2/26/2026



5.51 /Origina/3l0F-older//BDTP/002-/99-



2/26/2026



7.07 /Origina/3l0F-older//BDTP/002-/99-



2/26/2026



5.92 /Origina/3l0F-older//BDTP/002-/99-



  /Original Folder/BDTP



/99-



     /30- /



/002-



/



 2/26/2026 19,285.35



  /Original Folder/BDTP



/99-



    2/26/2026 618.16



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 9,842.62



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 647.71



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 2,806.53



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 8,802.60



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 2,063.01



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 1,998.28



/30- /



/009-



File Name

codingBug.

docx



Translated Name

Creating Bug DingTalk Notifications using coding.docx



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



--.docx



Knowledge Learning -- Load Testing Knowledge.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



BadCaseStudy.xlsx



BadCaseStudy.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 2021



2021 Interface Testing White _V1.02.pdf Paper_V1.02.pdf



 PDF



application/pdf



  Kibana



Using Kibana log queries to locate .docx problems.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 skyworking_



.docx



skyworking_Problem Identification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 web



.docx



Web Testing Essentials.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 kafka



.docx



Kafka and Message Queues.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



SQL.docx



application/vnd.openxmlformats-officedo Slow SQL Database Documentation.docx Word (.docx) cument.wordprocessingml.document



.docx



Interface test case design.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Neo4j_cql



Relationship Paths and Neo4j_cql .docx Queries.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Kibana



.docx



Kibana query logs.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Untitled.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 skywalking_



.docx



skywalking User Guide.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Charles.docx   EFK+SkyWalking+ SQL .xlsx



Charles Basic Usage Tutorial.docx

EFK+SkyWalking+Slow SQL, Alert Issue Log.xlsx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 Kibana



Finding problems during Kibana .docx testing.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 Perfdog_APP



.docx



application/vnd.openxmlformats-officedo Perfdog_APP Performance Monitoring.docx Word (.docx) cument.wordprocessingml.document



.docx



application/vnd.openxmlformats-officedo Persistent Computation Test Sharing.docx Word (.docx) cument.wordprocessingml.document



 Metersphere_



.docx



Metersphere_Testing Practices.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Physical World Technology Architecture.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 How to use tools to accurately locate .docx problems.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/99-



    2/26/2026 482.03



/30- /



/009-



2/26/2026



5.06 /Origina/3l0F-older//BDTP/009-/99-



2/26/2026



13.33 /Origina/3l0F-older//BDTP/009-/99-



  /Original Folder/BDTP



/99-



    2/26/2026 21,280.88



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 1,232.31



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 11,088.12



/30- /



/009-



2/26/2026



17.87 /Origina/3l0F-older//BDTP/009-/99-



  /Original Folder/BDTP



/99-



    2/26/2026 2,223.73



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 2,102.68



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 1,027.38



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 1,028.65



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 3,445.10



/30- /



/009-



2/26/2026



4.50 /Origina/3l0F-older//BDTP/009-/99-



  /Original Folder/BDTP



/99-



    2/26/2026 4,445.97



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 1,208.68



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 908.00



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 506.96



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 1,523.25



/30- /



/009-



2/26/2026



6.36 /Origina/3l0F-older//BDTP/009-/99-



  /Original Folder/BDTP



/99-



    2/26/2026 3,623.96



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 538.63



/30- /



/009-



  /Original Folder/BDTP



/99-



    2/26/2026 9,746.76



/30- /



/009-



File Name



Translated Name



Type



MIME type



-.docx



application/vnd.openxmlformats-officedo Knowledge Learning - Cloud Native.docx Word (.docx) cument.wordprocessingml.document



--.docx



Knowledge Learning - Quality Management



application/vnd.openxmlformats-officedo



Methods.docx



Word (.docx) cument.wordprocessingml.document



 DTX1.0



DTX1.0 Review and Sharing Questions .docx Summary.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.xlsx



Common Relationship Diagram Issues Compilation.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 Delivery Scope Configuration Data Source



application/vnd.openxmlformats-officedo



.docx Analysis.docx



Word (.docx) cument.wordprocessingml.document



.docx



Relationship routing interface testing methods.docx



. Persistent Business Logic Analysis and



docx



Problem Identification.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx



Twin Control Business Sharing.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  AI_agent



.docx



application/vnd.openxmlformats-officedo DingTalk AI_agent Practice Sharing.docx Word (.docx) cument.wordprocessingml.document



 AI .url



AI transcription.



  /



text/x-url



 AI .url



AI transcription.



  /



text/x-url



 Higress



Higress product introduction and usage .url instructions.



  /



text/x-url



AI-

2025.pdf



AI Native Application Architecture White Paper - Alibaba Cloud 2025.pdf



   2024



AI



.pdf



2024 Cloud-Native AI Technology - Architecture White Paper - Huawei

Cloud.pdf



 PDF



application/pdf



 PDF



application/pdf



2022.doc



Technical Disclosure Template 2022.doc Word (.doc) application/msword



2025.doc



Disclosure document template 2025.doc Word (.doc) application/msword



  IoT



. IoT-based persistent computing system and



application/vnd.openxmlformats-officedo



docx



method.docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



  /Original Folder/BDTP



/99-



    /30- /



/009-



 2/26/2026 1,008.49 /01-



2/26/2026



4.94 //0O1ri-gina/3l0F-older//BDTP/009-/99-



2/26/2026



7.10 //O03ri-gina/3l0F-older//BDTP/009-/99-



2/26/2026



324.51 //O03ri-gina/3l0F-older//BDTP/009-/99-



2/26/2026



86.46 //0O3ri-gina/3l0F-older//BDTP/009-/99-



2/26/2026



578.86 //0O2ri-gina/3l0F-older//BDTP/009-/99-



  /Original Folder/BDTP



/99-



    /30- /



/009-



 2/26/2026 4,288.05 /02-



  /Original Folder/BDTP



/99-



    /30- /



/009-



 2/26/2026 4,922.04 /02-



2/26/2026



  /Original Folder/BDTP



/99-



    /30- /



/20260114- AI



 421.30 Agent



2/26/2026



  /Original Folder/BDTP



/99-



    /30- /



/20260114- AI



 0.11 Agent



2/26/2026



0.11 /Origina/3l0F-older//BDTP/20260121-AI/99-



2/26/2026



0.11 /Origina/3l0F-older//BDTP/20260121-AI/99-



  /Original Folder/BDTP



/99-



    /30- /



/20260121-AI



 2/26/2026 155,947.99



  /Original Folder/BDTP



/99-



    /30- /



/20260121-AI



 2/26/2026 4,355.12



2/26/2026



  /Original Folder/BDTP



/99-



  34.50



/90-



2/26/2026



  /Original Folder/BDTP



/99-



  59.50



/90-



2/26/2026



  /Original Folder/BDTP



/99-



  473.09



/90- /2024



File Name



Translated Name



Type



MIME type



.doc



Relationship Graph Template Engine Patent



Application.doc



Word (.doc) application/msword



WebVie.wwps JavaScript Web.docx BIM.

docx



A method for command communication between Android WebView and JavaScript.wps

A custom form web component that supports batch editing.docx

A method to improve BIM interoperability.docx



 application/x-zip

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



-2024.xlsx



Patent Development Plan - 2024.xlsx



   axios http



. A method for generating multiple HTTP



docx



instances based on axios.docx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



  Android   .wps



A highly consistent synchronization device supporting offline massive data on Android.wps



application/x-zip



 PSG2024007 .docx



PSG2024007 - A Method for Temporal Prediction of Buildings Based on a Large Model of Heterogeneous Graph Temporal Hybrid Coding.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



 PSG2023041-



.docx



PSG2023041 - A Method for Calculating Fluid Direction Based on Fluid Pipeline Objects.docx



  neo4j .docx



An extension plugin that supports deep filtering by attribute in Neo4j.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx .docx



A method for loading digital twin 3D models



based on multi-threading and intelligent



application/vnd.openxmlformats-officedo



caching.docx



Word (.docx) cument.wordprocessingml.document



A visual inspection tool for building pipe connections.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



.docx .

docx



An Automatic Adjustment Mechanism for



Refrigeration Units Based on Environmental



application/vnd.openxmlformats-officedo



Changes.docx



Word (.docx) cument.wordprocessingml.document



A method for rapidly creating and



maintaining fully modular spaces based on



application/vnd.openxmlformats-officedo



3D architectural models.docx



Word (.docx) cument.wordprocessingml.document



-2025.xlsx



Patent Development Plan - 2025.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.docx .docx .doAcnxdroid .docx



A method for automatically generating directed topology of building pipe networks.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



A method for verifying 3D building models



application/vnd.openxmlformats-officedo



on a tablet device.docx



Word (.docx) cument.wordprocessingml.document



A mechanism to circumvent Android front-end memory killing.docx



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



An efficient data synchronization method for



application/vnd.openxmlformats-officedo



resource-constrained scenarios.docx



Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/99-



  82.50



/90- /2024



2/26/2026 2/26/2026 2/26/2026 2/26/2026 2/26/2026



  /Original Folder/BDTP



/99-



  593.35



/90- /2024



  /Original Folder/BDTP



/99-



  235.27



/90- /2024



  /Original Folder/BDTP



/99-



  500.64



/90- /2024



  /Original Folder/BDTP



/99-



  7.02



/90- /2024



  /Original Folder/BDTP



/99-



  482.01



/90- /2024



2/26/2026



  /Original Folder/BDTP



/99-



  889.94



/90- /2024



  /Original Folder/BDTP



/99-



   2/26/2026 404.89



/90- /



2/26/2026 2/26/2026



  /Original Folder/BDTP



/99-



   26.45



/90- /



  /Original Folder/BDTP



/99-



  43.62



/90- /2025



2/26/2026 2/26/2026



  /Original Folder/BDTP



/99-



  206.57



/90- /2025



  /Original Folder/BDTP



/99-



  495.51



/90- /2025



  /Original Folder/BDTP



/99-



  2/26/2026 1,874.95



/90- /2025



2/26/2026 2/26/2026



  /Original Folder/BDTP



/99-



  2,063.16



/90- /2025



  /Original Folder/BDTP



/99-



  6.09



/90- /2025



2/26/2026 2/26/2026 2/26/2026 2/26/2026



  /Original Folder/BDTP



/99-



  223.40



/90- /2025



  /Original Folder/BDTP



/99-



  333.91



/90- /2025



  /Original Folder/BDTP



/99-



  17.85



/90- /2025



  /Original Folder/BDTP



/99-



  74.26



/90- /2025



File Name



Translated Name



  _Android_ .docx



An offline communication and data storage mechanism for Android mobile devices.docx



 .docx



A State-Driven Device Twin Control Mechanism.docx



 .docx



A control device for orderly distribution of cluster tasks.docx



-.docx -BDTP

-20220826.docx



Keppel Asset Management Technical Solution Specification.docx

Keppel BDTP Technical Solution Specification - 20220826.docx



-BDTP.docx -BDTP

-20220920.docx



Keppel-BDTP Technical Solution Specification.docx

Keppel BDTP Technical Solution Specification - 20220920.docx



 IT_&_OT_



IT & OT Technical Review Requirements (1).docx (1).docx



 SagaCare



SagaCare Technical Solution .docx Specification.docx



 Beijing Carbon Factor Interface Design V1.1.docx V1.1.docx



.docx



Zhenqu Map Data Structure Description.docx



 IFC



.xlsx



SZ-IFC.



IFC export corresponding .xlsx file SZ-IFC Standard and Data Dictionary



xlsx



Comparison Table.xlsx



 GBT_51447-2021_ .pdf



GB/T 51447-2021 Building Information Modeling Storage Standard.pdf



Type



MIME type



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 PDF



application/pdf



.doc



Modeling Manual.doc



Word (.doc) application/msword



SZ-IFC1.3.0_20230403.zip



SZ-IFC1.3.0_20230403.zip



 (.zip) application/x-zip-compressed



3.2_.pdf 



3.2_Shenzhen Municipal Building Information Modeling Component-Level Model Unit Classification and Coding Standards (Draft for Comments).pdf



 PDF



application/pdf



 20220630    .pdf



20220630-Technical Guidelines for



Modeling and Delivery of Existing Important



_-_ Buildings in Shenzhen - Architectural



Engineering Volume - Copy.pdf



PDF



application/pdf



.doc SJG114-2.p0d2f2



Application for Construction Operation Manual.doc

SJG114-2022 Building Information Modeling Data Storage Standard.pdf



Word (.doc) application/msword



 PDF



application/pdf



IFC.zip



IFC.zip



 (.zip) application/x-zip-compressed



Change Date Size(KB)



Description



2/26/2026



  /Original Folder/BDTP



/99-



  89.35



/90- /2025



2/26/2026



  /Original Folder/BDTP



/99-



  223.96



/90- /2025



2/26/2026



  /Original Folder/BDTP



/99-



  189.59



/90- /2025



  /Original Folder/BDTP



/70-



  2/26/2026 4,814.15



/



  /Original Folder/BDTP



/70-



  2/26/2026 3,810.71



/



  /Original Folder/BDTP



/70-



  2/26/2026 832.87



/



  /Original Folder/BDTP



/70-



  2/26/2026 3,717.01



/



  /Original Folder/BDTP



/70-



  2/26/2026 372.57



/



  /Original Folder/BDTP



/70-



  2/26/2026 1,623.07



/



2/26/2026



20.52 /Origina/l Folder/BDTP-/70-



  /Original Folder/BDTP



/70-



  2/26/2026 154.06



/



  /Original Folder/BDTP



/70-



  2/26/2026 12,686.08



/



/SZ-IFC



2/26/2026



  /Original Folder/BDTP



/70-



  46.33



/



/SZ-IFC



  /Original Folder/BDTP



/70-



   2/26/2026 40,601.52



/



/ifc



  /Original Folder/BDTP



/70-



   2/26/2026 4,668.00



/



/ifc



  /Original Folder/BDTP



/70-



   2/26/2026 148,874.22



/



/ifc



  /Original Folder/BDTP



/70-



   2/26/2026 1,164.39



/



/ifc



  /Original Folder/BDTP



/70-



   2/26/2026 2,506.52



/



/ifc



  /Original Folder/BDTP



/70-



   2/26/2026 17,255.50



/



/ifc



  /Original Folder/BDTP



/70-



   2/26/2026 35,093.81



/



/ifc



2/26/2026 6,267.48 /Origina/l Folder/BD/TifcP//70-



File Name



 4403060050112200003_



  3



.zip



SZ-IFC.



xlsx

.docx IBMS-.



xlsx



Translated Name

4403060050112200003_Loucun Primary School Building 3 (Comprehensive Building).zip

SZ-IFC Standard and Data Dictionary Comparison Table.xlsx

UAE Pilot Project English Dictionary Support Scheme.docx

Binjiang IBMS Migration - R&D Workload Summary.xlsx



Type



MIME type



 (.zip) application/x-zip-compressed

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



 AI Native



.url



AI Native Summary and Review.



  AI



TB



. Instructions for synchronizing AI



url



spreadsheets and TB data. (url)



    1 AI



TB



. Document Storage No. 1, AI Table and TB



url



Interaction Process.url



/ / /



text/x-url text/x-url text/x-url



.url 1&.url .url - Saas.url



Enterprise personnel skills checklist.url

Feedback and comments on document storage No. 1. (URL)

Enterprise Personnel Skills Checklist Intelligent Agent Learning Version. url

SaaS environment upgrade and release schedule.



/ / / /



text/x-url text/x-url text/x-url text/x-url



.url



Quality Management Process.url



  /



text/x-url



.url



  Product lifecycle management process.url



/



text/x-url



  Research and Development Project - .url Approval Decision - Template.url



 Notification regarding the migration of



.url



Shimo Docs to DingTalk Docs.



  /



text/x-url



  /



text/x-url



.url



Document knowledge management process.url



/



 Initial deployment and delivery configuration



   .url



plan for IPO projects.



/



text/x-url text/x-url



.url (1).pptx .pptx



Version management process.url Chongqing City Science and Technology Sharing (1).pptx

Introduction to Digital Delivery.pptx



/

PPT (.pptx) PPT (.pptx)



text/x-url

application/vnd.openxmlformats-officedo cument.presentationml.presentation

application/vnd.openxmlformats-officedo cument.presentationml.presentation



Change Date Size(KB)



Description



2/26/2026 312,551.93 /Origina/l Folder/BD/TifcP//70-



2/26/2026 12,686.08 /Origina/l Folder/BD/TifcP//70-



2/26/2026



8.01 /Origina/l Folder/BDTP/70-



2/26/2026



  /Original Folder/BDTP



/70-



  13.04



/



2/27/2026



0.11 /Origina/Al IFolder/2601-/AI&/AI



2/27/2026



0.11 /Origina/Al IFolder/2601-/AI&/AI



2/27/2026



0.11 /Origina/Al IFolder/2601-/AI&/AI



2/27/2026



0.11 /Origina/Al IFolder/2601-//AI



2/27/2026



0.11 /Origina/Al IFolder/2601-//AI



2/27/2026



0.11 /Origina/Al IFolder/2601-//AI



2/27/2026



0.11 /Origina/Al IFolder/2601-//AI



2/27/2026



0.11 /Origina/Al IFolder/2601-/26/AI



2/27/2026



0.11 /Origina/Al IFolder/2601-/26/AI/



2/27/2026



0.11 /Origina/Al IFolder/2601-/26/AI/



2/27/2026



0.11 /Origina/Al IFolder/2601-/26/AI/



2/27/2026



0.11 /Origina/Al IFolder/2601-/26/AI/



2/27/2026



0.11 /Origina/Al IFolder/2601-/26/AI/



2/27/2026



0.11 /Origina/Al IFolder/2601-/26/AI/



  /Original Folder/2601-



/



 2/27/2026 179,299.10



  /Original Folder/2601-



/



 2/27/2026 127,256.32



File Name

 O2O  SOP(20241025 .pptx



Translated Name

O2O Name Meaning and Operation SOP (20241025).pptx



 .xlsx



A Review of the Digital Delivery Process Standards for the Nanchang MixC Project.xlsx



 ZTE Digital Delivery Retrospective (1)(1).xlsx (1)(1).xlsx



    Demand Definition - December 23, -2025 12 23 .xlsx 2025.xlsx



  Cooling - Standard Cold Source Data



--



.xlsx Calibration Information.xlsx



  Business Delivery Specification - AI



-AI



.docx Operation Supervisor.docx



7--.pptx



7-Courseware-Cooling Plant System Integration.pptx



  9 -



9 Courseware - Cold Storage System (2).pptx Binding Point Debugging (2).pptx



   8 - +



8 slides - Energy + Power Distribution .pptx System Integration.pptx



.pptx



Energy System Delivery.pptx



(2).pptx



Static delivery of cold source (2).pptx



(1).pptx



Model Verification (1).pptx



Type PPT (.pptx)



MIME type

application/vnd.openxmlformats-officedo cument.presentationml.presentation



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



.jpg .pptx .pptx .pptx .pptx



Autonomous Operation and Delivery.jpg

Data verification and supplementation at each stage.pptx

Autonomous Operation, Preparations Before Delivery.pptx

Chongqing City Science and Technology Sharing (Part 2).pptx

Chongqing Urban Science and Technology Sharing (Part 1).pptx



 (JPEG) image/jpeg

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



  -DDC



.xlsx



Jiangqiao Wanda Survey Form - DDC Valve



application/vnd.openxmlformats-officedo



Addition.xlsx



Excel (.xlsx) cument.spreadsheetml.sheet



  Chongming Wanda Survey Form -



-



.xlsx Connecting with Johnson Controls.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx-DDC .xlsx-Delta+



Xiangshan Wanda Survey Support Form DDC Valve Connection.xlsx

Yinzhou Wanda Survey Form - Connecting to Delta+ Temperature and Humidity Sensor.xlsx



Excel (.xlsx) Excel (.xlsx)



application/vnd.openxmlformats-officedo cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



  /Original Folder/2601-



/



 2/27/2026 10,607.59



2/27/2026



  /Original Folder/2601-



/



 52.99



2/27/2026



  /Original Folder/2601-



/



 113.17



  /Original Folder/2601-



/



 2/27/2026 746.26



2/27/2026



85.13 /Orig/iAnIal Folder/2601-/



  /Original Folder/2601-



/



  2/27/2026 43,742.06 /AI



  /Original Folder/2601-



/



   2/27/2026 26,019.47 /AI



/IOT



  /Original Folder/2601-



/



   2/27/2026 6,431.25 /AI



/IOT



  /Original Folder/2601-



/



   2/27/2026 6,413.58 /AI



/IOT



2/27/2026 9,804.30 /Orig/iAnIal Folder/2601-//



2/27/2026 62,892.03 /Orig/iAnIal Folder/2601-//



2/27/2026 12,534.85 /Orig/iAnIal Folder/2601-//



2/27/2026 2,230.95 /Orig/iAnIal Folder/2601-//



2/27/2026 13,066.73 /Orig/iAnIal Folder/2601-//



2/27/2026 7,346.49 /Orig/iAnIal Folder/2601-//



  /Original Folder/2601-



/



  2/27/2026 68,963.13 /AI



  /Original Folder/2601-



/



  2/27/2026 15,651.45 /AI



/Orig/inal Folder/2601--18/



2/27/2026



147.01 -0701

/Orig/inal Folder/2601--18/



2/27/2026



138.84 -0701

/Orig/inal Folder/2601--18/



2/27/2026



112.27 -0701

/Orig/inal Folder/2601--18/



2/27/2026 108.60 -0701



File Name



Translated Name



   -AB C . Wujiaochang Wanda Survey Form - AB



xlsx



Connection C Transformation.xlsx



-

Deltaxlsx.xlsx



Quzhou Kecheng Survey Form Connecting to Deltaxlsx.xlsx



Type



MIME type



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



-DDC+.xlsx



Jiangyin Wanda Survey Form DDC+Valve.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xlsx-DDC 

new.pptx

--

(1).xlsx



Wenzhou Longwan Survey Form - +DDC + Valve + Connection.xlsx

The shift leader delivers the purpose and objectives (new.pptx).

Cooling - Standard Cold Source Data Calibration Information (1).xlsx



Excel (.xlsx) PPT (.pptx) Excel (.xlsx)



application/vnd.openxmlformats-officedo cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo cument.presentationml.presentation

application/vnd.openxmlformats-officedo cument.spreadsheetml.sheet



  Tangshan Lunan Wanda - System



-



Delta.xlsx Integration Delta.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



    .xlsx



Jinan Weijiazhuang Wanda - Summary - - DDC+ - DDC+ Valve Replacement - Johnson

Controls.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



-DDC.xlsx



Dongying Xicheng Wanda - Replace DDC.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



-DDC+.xlsx



Taian Taishan Wanda - Replace DDC+ Valve.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



-.xlsx--DDC+ .xlsx-DDC-



Fushun Wanda Refrigeration Plant Promotion - Summary - Replacing DDC+Valve - Aiton.xlsx

Baoding Future Stone Wanda - DDC Replacement - Honeywell.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



    - DDC+ -



Wuqing Wanda - Replacement of .xlsx DDC+Valve - Siemens.xlsx



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



.xls



North District Summary Table.xls



-Delta.xlsx



Liaocheng Wanda - Connecting to Delta.xlsx



-.xlsx .xlsx-DDC+-



Chang'an Wanda - Connecting to Johnson Controls.xlsx

Jinan High-tech Wanda Summary - DDC+ Valve Replacement - Carrier.xlsx



   Heze Wanda - Replace DDC+ Valve - DDC+ -Delta.xlsx Delta.xlsx



-DDC+-.xlsx 00---

+DDC.xlsx



Jining Wanda - Replace DDC+Valve Trane.xlsx

00-Shenyang Tiexi Wanda-Summary Section-Connection + DDC.xlsx



Excel (.xls) application/vnd.ms-excel

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Change



Date Size(KB)



Description



/Orig/inal Folder/2601--18/



2/27/2026



151.39 -0701

/Orig/inal Folder/2601--18/



2/27/2026



105.17 -0701

/Orig/inal Folder/2601--18/



2/27/2026



147.42 -0701

/Orig/inal Folder/2601--18/



2/27/2026 112.97 -0701



  /Original Folder/2601-



/



  2/27/2026 28,677.59 /AI



2/27/2026



  /Original Folder/2601-



/



  87.50 /AI



2/27/2026 131.28 /Orig/inal Folder/2601--20/



2/27/2026 2/27/2026 2/27/2026



149.19 /Orig/inal Folder/2601--20/ 128.48 /Orig/inal Folder/2601--20/ 128.87 /Orig/inal Folder/2601--20/



2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026



159.57 /Orig/inal Folder/2601--20/ 149.80 /Orig/inal Folder/2601--20/ 132.90 /Orig/inal Folder/2601--20/ 24.50 /Orig/inal Folder/2601--20/ 131.58 /Orig/inal Folder/2601--20/ 131.56 /Orig/inal Folder/2601--20/ 155.46 /Orig/inal Folder/2601--20/ 128.97 /Orig/inal Folder/2601--20/ 137.00 /Orig/inal Folder/2601--20/ 157.49 /Orig/inal Folder/2601--20/



File Name



Translated Name



  Shenyang North Road Wanda Summary - DDC.xlsx Change DDC.xlsx



--DDC-.xlsx .xlsx--DDC-



Dezhou Decheng Wanda -- DDC Replacement - Carrier.xlsx

Qingdao Licang Wanda - Summary Table DDC Replacement - Siemens.xlsx



-DDC.xlsx -

-0830.xlsx

-

-2025.xlsx



Linyi Shanghai Road Wanda - Replace DDC.xlsx

Digital Delivery Department - Personnel Information Sheet - 0830.xlsx

Digital Delivery Department - Personnel Information Sheet - 2025.xlsx



 Digital delivery issue collection and .url follow-up.url



X--.pptx .docx .pptx 8.19.xlsx



X-Project Delivery-Quality Issues.pptx

[Analysis Report] ZTE Nanjing Jiangjunshan Project Delivery Analysis.docx

Training on "Rules and Impacts of Lighting Space Re-division".pptx

Review of Digital Delivery Process Standards for the Nanjing General Mountain Project (8.19.xlsx)



.xlsx



Internship Model Retrospective.xlsx



  .xlsx



Digital delivery + model team process + standard review of Xiamen Huli Wanda

Project.xlsx



. Digital delivery, commissioning,



xlsx



coordination, and sales issues.xlsx



  (1).xlsx



Fangshan Longhu Self-Operated Cold Source Project Digital Delivery Process Standard Review (1).xlsx



(1).xlsx



ZTE Digital Delivery Retrospective (1).xlsx



  AI -



AI Assistant - Problem Feedback and .url Handling System. url



   AI .url



0 Enterprise AI Assistant - Zero Delay from Feedback to Resolution.url



   - 1



. Model Terminology Glossary - Document



xlsx



No. 1 Terminology Collection.xlsx



   FAG - 1



Model FAG - Knowledge Collection No. 1 .xlsx (presumably a file name) .xlsx



  .jpg



Example of delivery of high-voltage power distribution system relationships (for electrical engineering professionals).jpg



Type



MIME type



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



/

PPT (.pptx)



text/x-url

application/vnd.openxmlformats-officedo cument.presentationml.presentation



application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo Excel (.xlsx) cument.spreadsheetml.sheet



Excel (.xlsx) Excel (.xlsx)



application/vnd.openxmlformats-officedo cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo cument.spreadsheetml.sheet



  /



text/x-url



/

Excel (.xlsx) Excel (.xlsx)



text/x-url

application/vnd.openxmlformats-officedo cument.spreadsheetml.sheet

application/vnd.openxmlformats-officedo cument.spreadsheetml.sheet



 (PNG) image/png



Change



Date Size(KB)



Description



2/27/2026 158.29 /Orig/inal Folder/2601--20/



2/27/2026 128.50 /Orig/inal Folder/2601--20/



2/27/2026 148.80 /Orig/inal Folder/2601--20/



2/27/2026 128.11 /Orig/inal Folder/2601--20/



  /Original Folder/2601-



/



  2/27/2026 336.28 /



  /Original Folder/2601-



/



  2/27/2026 280.46 /



2/27/2026



0.11 /Orig/inal Folder/2601-/



  /Original Folder/2601-



/



  2/27/2026 14,938.33 /



2/27/2026 2/27/2026



  /Original Folder/2601-



/



  1,680.25 /



  /Original Folder/2601-



/



  4,379.90 /



2/27/2026 2/27/2026



  /Original Folder/2601-



/



  1,949.49 /



75.26 /Orig/inal Folder/2601-/



2/27/2026 2/27/2026



71.78 /Orig/inal Folder/2601-/



  /Original Folder/2601-



/



  4,398.14 /



2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026 2/27/2026



49.53 /Orig/inal Folder/2601-/ 19.04 /Orig/inal Folder/2601-/ 0.11 /Orig/inal Folde/rA/2I601--/ 0.11 /Orig/inal Folde/rA/2I601--/ 7.10 /Orig/inal Folder/2601-/ 8.69 /Orig/inal Folder/2601-/



2/27/2026



55.06 /Orig/inal Folder/2601-/



File Name

.png .jpg - .jpg - .pptx .

pptx

.pptx



Translated Name

Example of chilled water pump network usage type.png

Example of delivery of terminal power distribution system relationship in high-voltage electrical engineering.jpg

Example of delivery of high-voltage power distribution system relationship in electrical engineering.jpg

Fundamentals of Air Conditioning and Water Supply and Drainage Engineering: Identification of Common Equipment.pptx

Fundamentals of High-Voltage Electrical Engineering and Identification of Common Equipment.pptx

Fundamentals of Low-Voltage Electrical and Fire Protection Electrical Systems: Identification of Common Equipment.pptx



Type

 (PNG)  (PNG)  (PNG)

PPT (.pptx)

PPT (.pptx)

PPT (.pptx)



MIME type image/png

image/png

image/png application/vnd.openxmlformats-officedo cument.presentationml.presentation application/vnd.openxmlformats-officedo cument.presentationml.presentation application/vnd.openxmlformats-officedo cument.presentationml.presentation



Chapter1-

20230210 V1.3.pptx



Chapter 1 - Overview of Security



application/vnd.openxmlformats-officedo



Professional Systems 20230210 V1.3.pptx PPT (.pptx) cument.presentationml.presentation



Chapter4-

20230206 V1.3.pptx



Chapter 4 - Introduction to Access Control



application/vnd.openxmlformats-officedo



Systems 20230206 V1.3.pptx



PPT (.pptx) cument.presentationml.presentation



Chapter3-

20230201 V1.3.pptx



Chapter 3 - Fundamentals of Video



application/vnd.openxmlformats-officedo



Surveillance Systems 20230201 V1.3.pptx PPT (.pptx) cument.presentationml.presentation



Chapter2-

20230209 V1.3.pptx



Chapter 2 - Fundamentals of Drawing Recognition 20230209 V1.3.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



Chapter5-

20230207 V1.3.pptx



Chapter 5 - Introduction to Intrusion Alarm



application/vnd.openxmlformats-officedo



Systems 20230207 V1.3.pptx



PPT (.pptx) cument.presentationml.presentation



Chapter6-

20230208 V1.3.pptx



Chapter 6 - Introduction to the Patrol System 20230208 V1.3.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



 Chapter 2--



.pptx



Chapter 5--

2.pptx



application/vnd.openxmlformats-officedo Chapter 2--Low Voltage Technology.pptx PPT (.pptx) cument.presentationml.presentation



Chapter 5--An Introduction to Weak Electronic Systems 2.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



 Chapter 3--



.pptx



Chapter 4--

1.pptx



Chapter 3--Common Drawing Recognition.pptx

Chapter 4--An Introduction to Weak Electronic Systems 1.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



Change



Date Size(KB)



Description



2/27/2026



34.57 /Orig/inal Folder/2601-/



2/27/2026



78.86 /Orig/inal Folder/2601-/



2/27/2026



38.66 /Orig/inal Folder/2601-/



2/27/2026 45,098.93 /Orig/inal Folder/2601/-/



2/27/2026 27,718.37 /Orig/inal Folder/2601/-/



2/27/2026 27,904.40 /Orig/inal Folder/2601/-/ 2/27/2026 5,214.39 /Orig/inal Folder/2601/-// 2/27/2026 5,936.57 /Orig/inal Folder/2601/-// 2/27/2026 6,200.86 /Orig/inal Folder/2601/-// 2/27/2026 5,361.22 /Orig/inal Folder/2601/-// 2/27/2026 6,745.11 /Orig/inal Folder/2601/-// 2/27/2026 5,366.80 /Orig/inal Folder/2601/-// 2/27/2026 5,182.73 /Orig/inal Folder/2601/-// 2/27/2026 4,436.52 /Orig/inal Folder/2601/-// 2/27/2026 2,148.76 /Orig/inal Folder/2601/-// 2/27/2026 7,979.48 /Orig/inal Folder/2601/-//



File Name



Translated Name



Type



MIME type



 Chapter 1--



Chapter 1--Overview of Low-Voltage .pptx Systems.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



 BA



_Yushu.pptx



5.20230106.pptx-



BA System Training_Yushu.pptx



PPT (.pptx)



5. Fire Emergency Lighting and Evacuation



Guidance System - Liu Feifei



20230106.pptx



PPT (.pptx)



application/vnd.openxmlformats-officedo cument.presentationml.presentation

application/vnd.openxmlformats-officedo cument.presentationml.presentation



4.-

20230105.pptx



4. Building Smoke Control and Exhaust System - Liu Feifei 20230105.pptx



 2.



  -



20221227.pptx



2. Fire Alarm System and Fire-Fighting Linkage Control System - Liu Feifei 20221227.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



1.-

20230110.pptx



1. Introduction to Fire Protection Design Drawings - Liu Feifei 20230110.pptx



 3.   -



20230104.pptx



3. Fire hydrant extinguishing system and automatic sprinkler system - Liu Feifei 20230104.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



6.-

20230109.pptx



6. Gas Fire Suppression System - Liu Feifei



application/vnd.openxmlformats-officedo



20230109.pptx



PPT (.pptx) cument.presentationml.presentation



   -Chapter3.pptx



- High Voltage - Chapter 3 - Terminal Power



application/vnd.openxmlformats-officedo



Distribution System - Basic Course.pptx PPT (.pptx) cument.presentationml.presentation



.-pCphtaxpter1-- .-pCphtaxpter2--



High Voltage Power Distribution System Chapter 1 - Basic Course.pptx

High Voltage Electricity - Chapter 2 - Low Voltage Power Distribution System - Basic Course.pptx



PPT (.pptx) PPT (.pptx)



application/vnd.openxmlformats-officedo cument.presentationml.presentation

application/vnd.openxmlformats-officedo cument.presentationml.presentation



.pptx



A Brief Analysis of the Fundamentals of Building Electrical Systems.pptx



  chapter 6



-



Chapter 6 HVAC Specialty - Ventilation



. Systems, Kitchen Exhaust Systems, and



pptx



Civil Defense Ventilation Systems.pptx



PPT (.pptx) PPT (.pptx)



chapter .pptx



2



-



Chapter 2 Heating, Ventilation and Air Conditioning - Central Cooling Systems.pptx



PPT (.pptx)



  chapter 4



.pptx



Chapter 4 Heating, Ventilation and Air



Conditioning - Central Heating and Cooling



Systems, Multi-Split Systems.pptx



PPT (.pptx)



chapter .pptx



3



-



Chapter 3 Heating, Ventilation and Air Conditioning - Central Heating Systems.pptx



PPT (.pptx)



application/vnd.openxmlformats-officedo cument.presentationml.presentation

application/vnd.openxmlformats-officedo cument.presentationml.presentation

application/vnd.openxmlformats-officedo cument.presentationml.presentation

application/vnd.openxmlformats-officedo cument.presentationml.presentation

application/vnd.openxmlformats-officedo cument.presentationml.presentation



Change



Date Size(KB)



Description



2/27/2026 2,859.78 /Orig/inal Folder/2601/-//



2/27/2026 1,162.93 /Orig/inal Folder/2601/-//



2/27/2026 1,551.59 /Orig/inal Folder/2601/-//



2/27/2026 2,170.16 /Orig/inal Folder/2601/-//



2/27/2026 5,103.75 /Orig/inal Folder/2601/-//



2/27/2026 5,651.63 /Orig/inal Folder/2601/-//



2/27/2026 5,031.94 /Orig/inal Folder/2601/-//



2/27/2026 3,898.01 /Orig/inal Folder/2601/-//



2/27/2026 4,791.75 /Orig/inal Folder/2601/-//



2/27/2026 5,728.80 /Orig/inal Folder/2601/-//



2/27/2026 3,422.25 /Orig/inal Folder/2601/-//



2/27/2026 8,124.38 /Orig/inal Folder/2601/-//



2/27/2026 9,571.22 /Orig/inal Folder/2601/-//



2/27/2026 7,548.09 /Orig/inal Folder/2601/-//



2/27/2026 4,919.10 /Orig/inal Folder/2601/-//



2/27/2026 4,051.48 /Orig/inal Folder/2601/-//



File Name

chapter 5 -.

pptx



Translated Name

Chapter 5 HVAC Specialty - Terminal Systems.pptx



Type



MIME type



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



 chapter 1



.pptx



PPT

-2022.6.pptx



Chapter 1 HVAC Drawings.pptx

Yushu PPT Template (Light Version) 2022.6.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



 chapter 2



.dps



Chapter 2 Domestic Water Supply System.dps



 application/octet-stream



 chapter 4



Chapter 4 Drainage and Rainwater .dps Systems.dps



 application/octet-stream



  chapter 5



Chapter 5 Greywater and Swimming Pool .dps Systems.dps



application/octet-stream



  chapter 6



Chapter 6 Soft Water and Direct Drinking .dps Water Systems.dps



application/octet-stream



 chapter 3



.dps



 Chapter 3 Domestic Hot Water System.dps



application/octet-stream



 chapter 1



.pptx



Chapter 1 Drawing Recognition.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



 chapter 4



Chapter 4 Drainage and Rainwater .pptx Systems.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



 chapter 6



Chapter 6 Soft Water and Direct Drinking



application/vnd.openxmlformats-officedo



.pptx Water Systems.pptx



PPT (.pptx) cument.presentationml.presentation



 chapter 2



.pptx



Chapter 2 Domestic Water Supply System.pptx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation



 chapter 3



.pptx



application/vnd.openxmlformats-officedo Chapter 3 Domestic Hot Water System.pptx PPT (.pptx) cument.presentationml.presentation



chapter 5 .pptx 5.5.1_.

docx

4.

docx



Chapter 5 Greywater and Swimming Pool Systems.pptx

5.5.1_General Process for Manual Relationship Delivery.docx

4. Digital Delivery Project Launch.docx



application/vnd.openxmlformats-officedo PPT (.pptx) cument.presentationml.presentation

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document

application/vnd.openxmlformats-officedo Word (.docx) cument.wordprocessingml.document



Change



Date Size(KB)



Description



2/27/2026 9,828.33 /Orig/inal Folder/2601/-//



2/27/2026 5,425.08 /Orig/inal Folder/2601/-//



2/27/2026 2

…[truncated at 500,000 chars; original file is larger]…
