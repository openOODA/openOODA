.PHONY: all verify check test file-law link-law clean

all: verify test

# The four explicitly listed Python files are GitHub tooling, not product payloads.
file-law:
	@forbidden="py js ts rb pl json yaml toml"; \
	violations=0; \
	for ext in $$forbidden; do \
		found=$$(find . -name "*.$$ext" -not -path "./.git/*" -not -path "./bin/*" -not -path "./dist/*" \
			-not -path "./.ooda-cache/*" \
			-not -path "./.github/scripts/finding_github.py" -not -path "./.github/scripts/publish_finding.py" \
			-not -path "./.github/scripts/test_finding_github.py" \
			-not -path "./.github/scripts/test_publish_finding.py" 2>/dev/null | head -3); \
		if [ -n "$$found" ]; then \
			echo "VIOLATION: .$$ext forbidden:"; echo "$$found"; violations=$$((violations+1)); \
		fi; \
	done; \
	if [ $$violations -gt 0 ]; then echo "FAIL: file-law violations"; exit 1; fi; \
	echo "PASS: file law holds"

link-law:
	@violations=0; \
	for f in $$(find . -type l -not -path "./.git/*" 2>/dev/null); do \
		echo "VIOLATION: symbolic link $$f"; violations=$$((violations+1)); \
	done; \
	for f in $$(find . -type f -links +1 -not -path "./.git/*" 2>/dev/null); do \
		echo "VIOLATION: hard link $$f"; violations=$$((violations+1)); \
	done; \
	if grep -qE '(^|[^a-zA-Z_-])ln[ ]-s' Makefile; then \
		echo "VIOLATION: the Makefile creates a symbolic link"; violations=$$((violations+1)); \
	fi; \
	if [ $$violations -gt 0 ]; then echo "FAIL: $$violations link law violations"; exit 1; fi; \
	echo "PASS: link law holds (no symbolic link, no hard link)"

check: file-law link-law
	@set -e; \
	mandatory="AGENTS.md README.md VERSION Makefile cards"; \
	companions="LICENSE LEGACY.md ROADMAP.md SECURITY.md THREAT_MODEL.md TRADEMARKS.md spec"; \
	for e in $$mandatory .gitattributes .gitignore; do \
		test -e "$$e" || { echo "ERR missing governance root entry $$e"; exit 1; }; \
	done; \
	for e in $$(find . -maxdepth 1 -mindepth 1 ! -name '.*' ! -name 'bin' ! -name 'dist' -printf '%f\n'); do \
		case " $$mandatory $$companions " in \
			*" $$e "*) ;; \
			*) echo "ERR unexpected root entry $$e"; exit 1 ;; \
		esac; \
	done; \
	test "$$(ls cards/*.md | wc -l)" -eq 9; \
	for c in ooda layers spec rules ui security privacy defense ports; do \
		f="cards/$$c.md"; \
		test -f "$$f" || { echo "ERR missing $$f"; exit 1; }; \
		l=$$(wc -l < "$$f"); \
		test "$$l" -ge 8 -a "$$l" -le 64 || { echo "ERR $$f lines=$$l outside 8..64"; exit 1; }; \
		grep -q "cards/$$c.md" README.md || { echo "ERR $$f not linked in README.md"; exit 1; }; \
	done; \
	for s in 01-lexical.md 02-types-layout.md 03-memory-capabilities.md 04-concurrency.md 05-abi-ffi.md 06-native-toolchain.md 07-ui-hig-shell.md; do \
		test -s "spec/$$s" || { echo "ERR missing or empty spec/$$s"; exit 1; }; \
	done; \
	grep -q 'linguist-language=OODA' .gitattributes || { echo "ERR .gitattributes missing OODA mapping"; exit 1; }; \
	grep -q 'Always import `ooda-standard`' AGENTS.md || { echo "ERR AGENTS.md missing ooda-standard reuse law"; exit 1; }; \
	echo "PASS: docs, specs, cards, and governance root verified"

verify: check

test: check
	@PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s .github/scripts -p 'test_*finding*.py'
	@echo "ALL TESTS PASSED"

clean:
	@rm -rf bin dist .ooda-cache
