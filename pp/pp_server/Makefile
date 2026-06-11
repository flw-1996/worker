# SPDX-License-Identifier: BSD-3-Clause
# Copyright(c) 2010-2014 Intel Corporation

# binary name
APP = pp_server
RELEASE = release

BB_SRC_FOLDER = ../../sensing/bb

IF_DIR := ../../if
SCRIPTS_DIR := ../../scripts
PARENT_REPO := $(shell git rev-parse --show-superproject-working-tree)
STANDALONE_IF_EXISTS := $(shell [ -d "../if" ] && echo "yes" || echo "no")
STANDALONE_SCRIPTS_EXISTS := $(shell [ -d "../scripts" ] && echo "yes" || echo "no")

ifeq ($(strip $(PARENT_REPO)),)
IF_DIR = ../if
ifeq ($(STANDALONE_IF_EXISTS),no)
$(warning "Not a submodule and the if dependency does not exist, cloning dependent repos...")
$(shell git clone https://gerrit.ericsson.se/FTCX/isac/if.git ../if)
endif
endif

ifeq ($(strip $(PARENT_REPO)),)
SCRIPTS_DIR = ../scripts
ifeq ($(STANDALONE_SCRIPTS_EXISTS),no)
$(warning "Not a submodule and the scripts dependency does not exist, cloning dependent repos...")
$(shell git clone https://gerrit.ericsson.se/FTCX/isac/scripts.git ../scripts)
endif
endif

# all source are stored in SRCS-y
SRCS-y := main.c mln_trace_points.c dispatch_lib.c stats.c common.c
SRCS_EXT := $(BB_SRC_FOLDER)/body/init/init_initShm.c

INCLUDES += -I$(BB_SRC_FOLDER)/api/commonExt
INCLUDES += -I$(IF_DIR)/sensingIf/api

PKGCONF ?= pkg-config

# Build using pkg-config variables if possible
ifneq ($(shell $(PKGCONF) --exists libdpdk && echo 0),0)
$(error "no installation of DPDK found")
endif

all: shared
.PHONY: shared static
shared: build/$(APP)-shared
	ln -sf $(APP)-shared build/$(APP)
static: build/$(APP)-static
	ln -sf $(APP)-static build/$(APP)

PC_FILE := $(shell $(PKGCONF) --path libdpdk 2>/dev/null)
CFLAGS += -fsanitize=address -g $(shell $(PKGCONF) --cflags libdpdk)
LDFLAGS_SHARED = $(shell $(PKGCONF) --libs libdpdk)
LDFLAGS_STATIC = $(shell $(PKGCONF) --static --libs libdpdk)

ifeq ($(MAKECMDGOALS),static)
# check for broken pkg-config
ifeq ($(shell echo $(LDFLAGS_STATIC) | grep 'whole-archive.*l:lib.*no-whole-archive'),)
$(warning "pkg-config output list does not contain drivers between 'whole-archive'/'no-whole-archive' flags.")
$(error "Cannot generate statically-linked binaries with this version of pkg-config")
endif
endif

CFLAGS += -Wall -Wextra
CFLAGS += -DALLOW_EXPERIMENTAL_API

build/$(APP)-shared: $(SRCS-y) $(SRCS_EXT) Makefile $(PC_FILE) | build
	$(CC) $(CFLAGS) $(INCLUDES) $(SRCS-y) -w $(SRCS_EXT) -o $@ $(LDFLAGS) $(LDFLAGS_SHARED)

build/$(APP)-static: $(SRCS-y) $(SRCS_EXT) Makefile $(PC_FILE) | build
	$(CC) $(CFLAGS) $(INCLUDES) $(SRCS-y) -w $(SRCS_EXT) -o $@ $(LDFLAGS) $(LDFLAGS_STATIC)

build:
	@mkdir -p $@

rel: all
	rm -rf $(RELEASE)
	mkdir $(RELEASE)
	cp -r build/ $(RELEASE)
	cp $(SCRIPTS_DIR)/utility.sh  $(RELEASE)
	cp $(SCRIPTS_DIR)/dpdk-devbind.py  $(RELEASE)
	cp *.sh $(RELEASE)
	cp .gdbinit $(RELEASE)

.PHONY: clean
clean:
	rm -f build/$(APP) build/$(APP)-static build/$(APP)-shared
	rm -rf $(RELEASE)
	test -d build && rmdir -p build || true
