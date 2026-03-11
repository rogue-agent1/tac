#!/usr/bin/env python3
"""tac - Reverse lines in files. Zero deps."""
import sys
def main():
    files=sys.argv[1:] or ['/dev/stdin']
    for f in files:
        lines=open(f).readlines() if f!='/dev/stdin' else sys.stdin.readlines()
        for l in reversed(lines):print(l,end='')
if __name__=='__main__':main()
