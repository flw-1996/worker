
V ?= @


PKG_NAME    := pp
PKG_DIR     := $(CURDIR)
GIT_VERSION := $(shell git describe --always --dirty 2> /dev/null || echo unknown)
GIT_COMMIT  := $(shell git rev-parse --short HEAD 2> /dev/null || echo unknown)
PKG_VERSION := $(patsubst v%,%,$(GIT_VERSION))
BUILD_DATE  := $(shell date -u '+%Y-%m-%d_%H:%M:%S')
UNAME_M     := $(shell uname -m || echo unknown)

CODECHECKER_REPORT_DIR = $(CURDIR)/codechecker_report
CODECHECKER_HTML_DIR   = $(CODECHECKER_REPORT_DIR)/report_html
CODECHECKER_VENV_DIR   = $(CURDIR)/codechecker-env

DEBPKG_DIR  := $(PKG_DIR)/debpkg
DEBPKG_ARCH := unknown
ifeq ($(UNAME_M),amd64)
  DEBPKG_ARCH := amd64
endif
ifeq ($(UNAME_M),x86_64)
  DEBPKG_ARCH := amd64
endif
ifeq ($(UNAME_M),i386)
  DEBPKG_ARCH := i386
endif
ifeq ($(UNAME_M),i686)
  DEBPKG_ARCH := i386
endif
ifeq ($(DEBPKG_ARCH),unknown)
  $(error Failed to determine architecture)
endif

all: rel

.PHONY:	rel scp clean
clean:
	$(V)$(foreach DIR, pp_server pp_client, $(MAKE) -C $(DIR) clean;)

rel:
	$(V)$(MAKE) -C pp_server rel
	$(V)$(MAKE) -C pp_client rel
#	$(V)$ cp ../scripts/*.sh       ./pp_server/release
#	$(V)$ cp ../scripts/*.py       ./pp_server/release
#	$(V)$ cp ../../../scripts/*.sh ./pp_server/release
#	$(V)$ cp ../../../scripts/*.py ./pp_server/release

scp: rel
	$(V)$ echo "Start to scp releases..."
	$(V)$ sshpass -p $(PASSWORD) scp -r ./pp_server/release/* $(DEST_USER)@$(PLATFORM_E2E):$(DEST_PATH)/pp_server/
	$(V)$ sshpass -p $(PASSWORD) scp -r ./pp_client/release/* $(DEST_USER)@$(PLATFORM_E2E):$(DEST_PATH)/pp_client/
	$(V)$ echo "End scp releases."


.PHONY: deb
deb:
	@@echo "### Building Debian package pp_$(PKG_VERSION)_$(DEBPKG_ARCH).deb ###"
	$(V_CMD)$(RM) -r $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH)
	$(V_CMD)mkdir -p $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH)/DEBIAN
	$(V_CMD)cp -r ./pp_server/release $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH)/pp_server_release
	$(V_CMD)cp -r ./pp_client/release $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH)/pp_client_release
	$(V_CMD)echo "Package: $(PKG_NAME)" > $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH)/DEBIAN/control
	$(V_CMD)echo "Version: $(PKG_VERSION)" >> $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH)/DEBIAN/control
	$(V_CMD)echo "Section: base" >> $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH)/DEBIAN/control
	$(V_CMD)echo "Priority: optional" >> $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH)/DEBIAN/control
	$(V_CMD)echo "Architecture: $(DEBPKG_ARCH)" >> $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH)/DEBIAN/control
	$(V_CMD)echo "Maintainer: XFT Mango <PDLBDG22EX@pdl.internal.ericsson.com>" >> $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH)/DEBIAN/control
	$(V_CMD)echo "Description: Ericsson JCAS PP" >> $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH)/DEBIAN/control
	$(V_CMD)fakeroot dpkg-deb --build $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH) $(DEBPKG_DIR)/pp_$(PKG_VERSION)_$(DEBPKG_ARCH).deb

# Codechecker scenario
$(CODECHECKER_REPORT_DIR):
	@mkdir -p $(CODECHECKER_REPORT_DIR)
	@mkdir -p $(CODECHECKER_HTML_DIR)

cc_check: $(CODECHECKER_REPORT_DIR)
	@if [ -d $(CODECHECKER_VENV_DIR) ]; then \
		. $(CODECHECKER_VENV_DIR)/bin/activate; \
		CodeChecker check -b "make clean && make" -o $(CODECHECKER_REPORT_DIR); \
		CodeChecker parse $(CODECHECKER_REPORT_DIR) -e html -o  $(CODECHECKER_HTML_DIR); \
		echo "HTML report generated at $(CODECHECKER_HTML_DIR)/index.html"; \
	else \
		echo "CodeChecker binary not found, please "source gitenv.sh"."; \
	fi

cc_show_html:
	@if [ -f $(CODECHECKER_HTML_DIR)/index.html ]; then \
		google-chrome $(CODECHECKER_HTML_DIR)/statistics.html; \
	else \
		echo "HTML resource not found, try to run CodeChecker check."; \
	fi