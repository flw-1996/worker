#!/bin/bash
sudo find . -name *.trace -o -type d -name "rte-*" |xargs sudo rm -rf
