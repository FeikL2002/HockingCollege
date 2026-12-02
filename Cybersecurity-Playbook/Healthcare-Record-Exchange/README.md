# Fictional Healthcare Record Exchange

An interactive, three-step teaching example of two offices exchanging a selected care summary while keeping separate patient-record systems. All people, visits, identifiers, and audit events shown here are fictional. This project was created with Codex assistance as an AI-assisted learning example.

Open [the walkthrough](index.html) in a modern browser after downloading or cloning this folder. GitHub's file view displays the HTML source; this repository publication does not establish a GitHub Pages site.

## Run locally

The walkthrough is a single HTML file with its required styles and control scripts embedded. It needs no account, installation, backend, or internet connection. Download `index.html` and open it in your browser. Use **Next step** and **Previous step** to move between the source office, summary preparation, and receiving office. The browser may remember the current step in local storage; no patient information is sent anywhere.

If your browser restricts locally opened files, serve this folder with Python 3:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8000/` in your browser. Stop the local server with Ctrl+C.

## What the walkthrough shows

1. **Source office:** Its fictional system contains two patients. Billy Example has three visits and the office-specific record ID `OFFICE-A-001`.
2. **Prepare a care summary:** Two of Billy's visit summaries are selected for Johnny's office. One visit remains only in the source chart in this example. The original chart stays with the source office. The zero-filled SSN `000-00-0000` is labeled as an invalid placeholder and omitted from the example summary. SSA identifies zero-filled SSN number groups as invalid. [SSA's invalid-SSN guidance](https://secure.ssa.gov/apps10/poms.nsf/lnx/0110201035)
3. **Receiving office:** Johnny's system uses its own local ID, `OFFICE-B-901`, and shows the two received summaries after a simulated patient-match review. The displayed send, receive, and review events illustrate an audit trail; they are prewritten teaching data.

The two different local IDs illustrate why an incoming record needs to be associated with the correct person in the receiving system. Patient matching uses identifying information to link records across systems; this example displays the result without implementing a matching algorithm. [HealthIT.gov: Patient Identity and Patient Record Matching](https://healthit.gov/standards-and-technology/patient-identity-and-patient-record-matching/)

## EHR, HIE, and Direct

An **electronic health record (EHR)** is a digital patient-record system. **Health information exchange (HIE)** describes electronic sharing of health information among authorized participants. Directed exchange can support sending selected information to another provider for care. The offices in this teaching model remain separate systems rather than sharing one database. [HealthIT.gov: Health Information Exchange](https://healthit.gov/health-it-basics/hie/)

**Direct secure messaging** is a real approach for sending health information between trusted participants. It can carry documents and attachments. The walkthrough labels its transfer as a *simulated Direct secure message with a care-summary document*. It does not send a Direct message, connect to a Health Information Service Provider, or create a standards-compliant clinical document. [DirectTrust: Direct Secure Messaging](https://directtrust.org/what-we-do/direct-secure-messaging)

The JSON shown on step two is a simplified representation of the document's contents. It is not a FHIR resource or a claim of FHIR conformance. FHIR defines exchange protocols and content models that need appropriate security protections; implementing a content format alone does not supply authentication, authorization, transport security, or auditing. [HL7 FHIR: Security](https://www.hl7.org/fhir/security.html)

## Included Python examples

These examples run independently of the walkthrough using Python 3 and the standard library. They do not provide its backend or connect to any network or clinical system.

| File | Purpose | Run |
| --- | --- | --- |
| [networking_functions_example.py](networking_functions_example.py) | Practice functions by converting bytes per second to megabits per second and back, using decimal megabits and fictional example rates. | `python3 networking_functions_example.py` |
| [fake_patient_records_example.py](fake_patient_records_example.py) | Practice a dictionary lookup with two hard-coded fictional patients, Alex Example and Sam Sample. These are separate examples from Billy's walkthrough. | `python3 fake_patient_records_example.py` |

## Scope and validation

Authentication, sharing permission, recipient verification, patient matching, transfer, and audit labels are simulated. There is no real login, encrypted exchange, durable clinical database, actual access-control decision, live hospital connection, or real patient information in this package. It does not demonstrate clinical safety, regulatory compliance, or production readiness. Use only fictional data when experimenting with it.

The original walkthrough was checked interactively through all three steps before export. Offline checks also covered step navigation and bounds, stage visibility, labels, disabled buttons, saved-step restoration, JavaScript syntax, both Python entry points, conversion reference values and round trips, and existing/missing fictional patient lookups. These checks verify the teaching logic; they do not validate a real healthcare integration.

The standalone page was exported from the original editable walkthrough using the Codex visualization renderer. Required CSS and control scripts are embedded. An unused external icon loader was removed because the walkthrough uses labeled native buttons and no icons.
