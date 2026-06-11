# SPDX-License-Identifier: BSD-3-Clause
# Copyright(c) 2010-2014 Intel Corporation



#PLATFORM_E2E = 10.166.163.48
#DEST_USER = xe
#PASSWORD = xe123456
#DEST_PATH = /ssd0/xe/tools/jcasrecord

# keysight F64, R740 server
#PLATFORM_E2E = 10.166.163.135
#DEST_USER = xe
#PASSWORD = xe123456
#DEST_PATH = /home/xe/realbox/keysight/f64/pcap



# binary name
APP = realbox_rec
RELEASE = release
RELEASE_INTEL = release_intel
RELEASE_MLX = release_mlx

# all source are stored in SRCS-y
SRCS-y := main.c mln_pcapng.c mln_common.c rb_trace_points.c dispatch_lib.c stats.c
#SRCS-y := main.c mln_trace_points.c

PKGCONF ?= pkg-config

# Build using pkg-config variables if possible
ifneq ($(shell $(PKGCONF) --exists libdpdk && echo 0),0)
$(error "no installation of DPDK found")
endif

all: static
.PHONY: shared static
shared: build/$(APP)-shared
	ln -sf $(APP)-shared build/$(APP)
static: build/$(APP)-static
	ln -sf $(APP)-static build/$(APP)

PC_FILE := $(shell $(PKGCONF) --path libdpdk 2>/dev/null)
CFLAGS += -g $(shell $(PKGCONF) --cflags libdpdk)
LDFLAGS_SHARED = $(shell $(PKGCONF) --libs libdpdk)
LDFLAGS_STATIC = $(shell $(PKGCONF) --static --libs libdpdk)

#TODO
CFLAGS += -I../inc
LDFLAGS += -L/usr/lib/x86_64-linux-gnu/mstflint/

ifeq ($(MAKECMDGOALS),static)
# check for broken pkg-config
ifeq ($(shell echo $(LDFLAGS_STATIC) | grep 'whole-archive.*l:lib.*no-whole-archive'),)
$(warning "pkg-config output list does not contain drivers between 'whole-archive'/'no-whole-archive' flags.")
$(error "Cannot generate statically-linked binaries with this version of pkg-config")
endif
endif

CFLAGS += -DALLOW_EXPERIMENTAL_API

build/$(APP)-shared: $(SRCS-y) Makefile $(PC_FILE) | build
	$(CC) $(CFLAGS) $(SRCS-y) -o $@ $(LDFLAGS) $(LDFLAGS_SHARED)

build/$(APP)-static: $(SRCS-y) Makefile $(PC_FILE) | build
	$(CC) $(CFLAGS) $(SRCS-y) -o $@ $(LDFLAGS) $(LDFLAGS_STATIC)

build:
	@mkdir -p $@

#rel: all
#	rm -rf $(RELEASE)
#	mkdir $(RELEASE)
#	cp -r build/ $(RELEASE)
#	cp *.sh $(RELEASE)
#	cp ./usertools/*.py $(RELEASE)
#	cp .gdbinit $(RELEASE)
#	cp README.JCAS.md $(RELEASE)
#	cp list_interfaces.sh $(RELEASE)

rel_mlx: all
	rm -rf $(RELEASE_MLX)
	mkdir $(RELEASE_MLX)
	cp -r build/ $(RELEASE_MLX)
	cp *.sh $(RELEASE_MLX)
	cp ./usertools/*.py $(RELEASE_MLX)
	cp .gdbinit $(RELEASE_MLX)
	cp *.md $(RELEASE_MLX)
	cp list_interfaces.sh $(RELEASE_MLX)
	cp -r bin/ $(RELEASE_MLX)

rel_intel: all
	rm -rf $(RELEASE_INTEL)
	mkdir $(RELEASE_INTEL)
	cp -r build/ $(RELEASE_INTEL)
	cp *.sh $(RELEASE_INTEL)
	cp ./usertools/*.py $(RELEASE_INTEL)
	cp .gdbinit $(RELEASE_INTEL)
	cp *.md $(RELEASE_INTEL)
	cp list_interfaces.sh $(RELEASE_INTEL)
	cp -r bin/ $(RELEASE_INTEL)

#scp: rel
#	$(V)$ echo "Start to scp releases..."
#	$(V)$ sshpass -p $(PASSWORD) scp -r ./release/* $(DEST_USER)@$(PLATFORM_E2E):$(DEST_PATH)
#	$(V)$ echo "End scp releases."

.PHONY: clean
clean:
	rm -f build/$(APP) build/$(APP)-static build/$(APP)-shared
	test -d build && rmdir -p build || true
