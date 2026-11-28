# GND identifier claim audit

An offline static audit of documented GND-identifier claims against Python source. It scans root README and Markdown files under docs, excluding fenced blocks, and parses source without executing it.

## Usage

```
gnd-validation-claim-audit audit .
gnd-validation-claim-audit audit . --json --fail-on medium --ignore tests/
python3 -m gnd_validation_claim_audit --version
```

The default threshold is high; medium includes test-only evidence. Repeat the ignore option for multiple path prefixes. Exit status is 0 for pass, 2 for a finding at the threshold, and 1 for usage or I/O errors.

Findings use these identifiers:

```
documented-gnd-validation-claim-false
documented-no-gnd-validation-claim-false
```

## Matched phrases

```
validate gnd
validates gnd
validating gnd
gnd validation
gnd validations
gnd validator
gnd validation check
gnd check
check gnd
verify gnd
gnd verification
gnd is valid
gnd is invalid
valid gnd
invalid gnd
gnd validity
gnd format validation
validate gnd format
gnd length validation
gnd character validation
is valid gnd
is gnd valid
gnd validation library
gnd validation function
gnd validation tool
checks gnd
checking gnd
verifies gnd
verifying gnd
validate gnd id
validates gnd id
validating gnd id
gnd id validation
gnd id validations
gnd id validator
gnd id validation check
gnd id check
check gnd id
verify gnd id
gnd id verification
gnd id is valid
gnd id is invalid
valid gnd id
invalid gnd id
gnd id validity
gnd id format validation
validate gnd id format
is valid gnd id
is gnd id valid
gnd id validation library
no gnd validation
does not validate gnd
no gnd validator
no gnd validation check
does not support gnd validation
without gnd validation
gnd validation not supported
gnd validation not available
cannot validate gnd
cannot check gnd
does not check gnd
no gnd check
does not verify gnd
no gnd verification
gnd validation not implemented
does not validate gnd format
no gnd id validation
does not validate gnd id
no gnd id validator
gnd id validation not supported
cannot validate gnd id
does not verify gnd id
no gnd id verification
gnd id validation not implemented
```

```
gnd
gnd id
d-nb.info
gnd:
identifier
digits
prefix
suffix
```

## Limitations

A conversion call builds a resolver address and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct pattern match is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A VIAF call judges a virtual authority file identifier string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

The check character is never verified, so a wrong check digit still passes the shape check.

A prefixed form is accepted: GND:118540238 is accepted.

A space after the prefix fails: gnd: 118540238 is rejected.

A trailing space passes the shape check.

A trailing newline passes the shape check.

A leading space fails the shape check.

A resolver form is accepted: https://d-nb.info/gnd/118540238 is accepted.

A resolver form passes on a prefix: https://d-nb.info/gnd/118540238?x=1 is accepted.

A trailing slash passes: 118540238/ is accepted.

An empty string fails the shape check.

A single-character slip in the digits still passes the shape check.

A conversion call raises on invalid input: to_url rejects garbage.

A normalizing call raises on invalid input: normalize_gnd rejects garbage.

A bare number with a leading zero fails: 012345678 is rejected.

Ten digits pass the shape check: 1234567890 is accepted.

Thirteen digits pass on a prefix: 1234567890123 is accepted.

One digit fails the shape check: 1 is rejected.

Eight digits fail the shape check: 11854023 is rejected.

A bare domain without a scheme passes: d-nb.info/gnd/118540238 is accepted.

A query string passes on a prefix: 118540238?x=1 is accepted.

Non-string input raises an error instead of judging.

A bare digit string is also a well-formed VIAF-shaped string and a well-formed PMID-shaped string.

A detection call on a bare number returns gnd and pmid.

A trailing tab passes the shape check.

A normalizing call prefixes the identifier instead of judging it.

A hyphenated form is accepted: 4079154-3 is accepted.

A hyphen without a check digit fails: 4079154- is rejected.

A lowercase x is not a check character: 118540238x matches only its nine-digit prefix.

There is no end anchor, so trailing characters pass the shape check.

A hyphenated ISBN-shaped string can match a prefix: 978-3-16-148410-0 is accepted.

A registry lookup does not judge the shape of a string.

A length check does not establish the complete shape.

A digit check does not establish the complete shape.

A prefix check does not establish the complete shape.

A normalizer extracts and prefixes an identifier without judging it.

Scheme detection classifies possible identifiers without judging them.

A regular expression call does not count as a library judgement.

An unrelated identifier predicate does not establish the relevant judgement.

The unrelated package named gnd does not provide the relevant route.

The idutils predicate returns a match object or None and uses a prefix match. Normalization and scheme detection do not establish a judgement. Local definitions can shadow imported names, and syntax inspection cannot establish runtime behavior.

```
validate gnd
```

The bare phrase above can describe a manual runbook step.

```
gnd validation
```

The bare phrase above can describe a roadmap feature.

```
gnd validator
```

The bare phrase above can describe a hosted web page.

```
gnd check
```

The bare phrase above can describe a field-presence lint rule.

```
check gnd
```

The bare phrase above can describe a manual runbook step.

```
verify gnd
```

The bare phrase above can describe a visual account confirmation.

```
gnd validation check
```

The bare phrase above can describe a field-presence check.

```
valid gnd
```

The bare phrase above can appear as example output.

```
gnd is valid
```

The bare phrase above can appear as example error text.

```
gnd is invalid
```

The bare phrase above can name a configuration flag or column.

```
gnd validity
```

The bare phrase above can describe a format without code.

```
gnd format validation
```

The bare phrase above can describe a shape-only check.

```
validate gnd format
```

The bare phrase above can name a specification section.

```
validate gnd id
```

The bare phrase above can describe a manual runbook step.

```
gnd id validation
```

The bare phrase above can describe a manual runbook step.

```
check gnd id
```

The bare phrase above can describe a manual runbook step.

```
verify gnd id
```

The bare phrase above can name a specification section.

```
gnd id check
```

The bare phrase above can name a reference-data checklist item.

```
gnd id validation check
```

The bare phrase above can describe a result from an external platform.

```
gnd id validator
```

The bare phrase above alone names a string without judging it.

```
gnd
```

The bare phrase above alone does not claim a judgement.

```
gnd id
```

The bare phrase above alone does not claim a judgement.

```
d-nb.info
```

The bare phrase above alone does not claim a judgement.

```
gnd:
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
digits
```

The bare phrase above alone does not claim a judgement.

```
prefix
```

The bare phrase above alone does not claim a judgement.

```
suffix
```

The bare phrase above alone does not claim a judgement.

## Differentiation

This audit does not cover the following neighbouring capabilities.

Fetching a GND entity over the network (the record-lookup family).

Reading a GND ID out of text or a document (the extraction family).

Checking whether a string is a well-formed virtual authority file identifier string (the viaf family).

Checking whether a string is a well-formed wikidata identifier string (the wikidata family).

Checking whether a string is a well-formed digital object identifier string (the doi family).

Checking whether a string is a well-formed handle-system string (the handle family).

Checking whether a string is a well-formed archival resource key (the ark family).

Checking whether a string is a well-formed uniform resource name (the urn family).

Checking whether a string is a well-formed preprint identifier string (the arxiv family).

Checking whether a string is a well-formed bare decimal integer string (the pmid family).

Checking whether a string is a well-formed PubMed Central ID string (the pmcid family).

Checking whether a string is a well-formed text-content string (the istc family).

Checking whether a string is a well-formed science-resource string (the cstr family).

Checking whether a string is a well-formed openalex identifier string (the openalex family).

Checking whether a string is a well-formed ror string (the ror family).

Checking whether a string is a well-formed archive string (the hal family).

Checking whether a string is a well-formed software-heritage string (the swh family).

Checking whether a string is a well-formed research-resource string (the rrid family).

Checking whether a string is a well-formed six-letter classification string (the cfi family).

Checking whether a creditor-reference string is well-formed (the creditor-reference family).

Reading a classification string out of a document (the classification-code-extraction family).

Looking a string up by its classification code (the classification-code-lookup family).

Assigning a new classification code to a string (the classification-code-assignment family).

Checking whether input is checked at all (the generic validation family).

Checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the ISBN-validation family).

Checking whether a serial number passes the ISSN check digit (the ISSN-validation family).

Checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).

Checking whether a universally unique identifier string is well-formed (the UUID-validation family).

Checking whether a version string is a well-formed semantic version (the semver-validation family).

Checking whether a hardware address string is well-formed (the MAC-address-validation family).

Checking whether a business identifier code string is well-formed (the BIC-validation family).

Checking whether a cron-expression string is well-formed (the cron-expression-validation family).

Turning a cron-expression string into a human-readable sentence (the cron-expression-description family).

Checking whether anything runs on a schedule (the scheduled-execution family).

Checking whether a date string is well-formed (the date-validation family).

Checking whether a call times out (the timeout family).

Checking whether a payment is processed (the payment-processing family).

Reading a card number out of a document (the credit-card-extraction family).

Checking whether a user is authenticated (the auth family).

Hashing a password (the password-hashing family).

Generating a password (the password-generation family).

Encrypting a PDF (the PDF-encryption family).

Sending an email (the email-sending family).

Sending a text message (the SMS-sending family).

Reading data out of a document (the document-extraction family).

Scanning a barcode (the barcode-scanning family).

Checking whether an email address is well-formed (the email-validation family).

Checking whether a phone number is well-formed (the phone-validation family).

Checking whether a password is strong (the password-strength family).

Checking whether a document matches a JSON Schema (the JSON-Schema-validation family).

Checking whether a card number is well-formed (the credit-card-validation family).

Checking whether a domain name is well-formed (the domain-validation family).

Checking whether a URL is well-formed (the URL-validation family).

Checking whether an IP address is well-formed (the IP-validation family).

Parsing JSON (the JSON-parsing family).

Matching a regular expression (the regex family).

Parsing a URL (the URL-parsing family).

Fetching a URL (the URL-fetching family).

Resolving a domain name (the DNS family).

Generating a barcode (the barcode-generation family).

Reading an account number out of a document (the account-extraction family).

Reading a vehicle identification number out of a document (the VIN-extraction family).

Decoding a vehicle identification number (the VIN-decoding family).

Looking up a vehicle identification number's history (the VIN-history-lookup family).

Checking whether a hex color string is well-formed (the hex-color-validation family).

Checking whether a researcher identifier string is well-formed (the ORCID-validation family).

Checking whether a name identifier string is well-formed (the ISNI-validation family).

Checking whether a chemical registry number string is well-formed (the CASRN-validation family).

Checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).

Checking whether a securities identifier string is well-formed (the ISIN-validation family).

Looking up a securities identifier's record (the ISIN-record-query family).

Reading a securities identifier out of a document (the ISIN-extraction family).

Checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a GND ID).

Checking whether a device identifier string is well-formed (the IMEI-validation family).

Checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).

Checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).

Checking whether a music number string is well-formed (the ISMN-validation family).

Checking whether an audiovisual number string is well-formed (the ISAN-validation family).

Checking whether a release identifier string is well-formed (the GRid-validation family).

Checking whether a barcode number string is well-formed (the EAN-validation family).

Checking whether a serial number string is well-formed (the generic-serial-number family).

Checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).

Looking up a financial instrument identifier's record (the FIGI-record-query family).

Reading a financial instrument identifier out of a document (the FIGI-extraction family).

Checking whether a recording code string is well-formed (the ISRC-validation family).

Checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).

Checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).

Checking whether a Tron address string is well-formed (the Tron-address-validation family).

Checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).

Checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).

Checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).

Checking whether a transaction hash string is well-formed (the transaction-hash-validation family).

Checking whether a private key string is well-formed (the private-key- validation family).

Looking up a balance or transactions on a block explorer (the block-explorer family).

Generating an address (the address-generation family).

Reading an address out of a document (the address-extraction family).

Confirming receipt of a payment (the payment-receipt family).

Reading a spreadsheet (the spreadsheet-reading family).

Generating a spreadsheet (the spreadsheet-generation family).

Reading a Word document (the Word-reading family).

Generating a Word document (the Word-generation family).

Reading a presentation (the presentation-reading family).

Generating a presentation (the presentation-generation family).

Extracting text from a PDF (the PDF-extraction family).

Generating a PDF (the PDF-generation family).

Merging PDFs (the PDF-merging family).

Splitting a PDF (the PDF-splitting family).

Rotating a PDF (the PDF-rotation family).

Filling a PDF form (the PDF-form-filling family).

Watermarking a PDF (the PDF-watermarking family).

Redacting a PDF (the PDF-redaction family).

Compressing a PDF (the PDF-compression family).

Annotating a PDF (the PDF-annotation family).

Checking whether a container number string is well-formed (the container-number-validation family).

Checking whether a library identifier string is well-formed (the ISIL-validation family).

Checking whether a ship number string is well-formed (the IMO-validation family).

Checking whether a subscriber identity string is well-formed (the IMSI-validation family).

Checking whether a tax identifier string is well-formed (the VATIN-validation family).

Checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).

Checking whether a classification string is well-formed (the classification-validation family).

Checking whether a six-character classification string is well-formed (the CFI-validation family).
