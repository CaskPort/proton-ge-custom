# Included after the configured Makefile to use its exact Docker invocation.
.PHONY: proton18-cache-witness
proton18-cache-witness:
	test "$(ENABLE_CCACHE)" = 1
	mkdir -p "$(CCACHE_DIR)" "$(CARGO_HOME)"
	$(DOCKER_BASE) /bin/bash "$(SRC)/scripts/ci/proton18-cache-witness.sh"

# Exact SDK/default Docker security gate; do not restore or populate cache yet.
.PHONY: proton18-secure-socket-witness
proton18-secure-socket-witness:
	test "$(ENABLE_CCACHE)" = 1
	mkdir -p "$(CCACHE_DIR)" "$(CARGO_HOME)"
	$(DOCKER_BASE) /bin/bash "$(SRC)/scripts/ci/proton18-secure-build-gate.sh" "$(SRC)"
