---
name: pwn-general-methodology
description: General CTF binary exploitation workflow, reconnaissance methodology, tool selection guide, and systematic problem-solving approach for pwn challenges. Use when starting a new CTF binary challenge, unsure which exploitation technique to use, need a systematic approach to binary analysis, or want guidance on tool selection (gdb vs ltrace vs strings). Includes complete workflow from initial recon to exploitation, common CTF patterns, and troubleshooting guides.
---

# General PWN Methodology

Complete systematic approach to solving CTF binary exploitation challenges.

## Exploitation Workflow

### Phase 1: Reconnaissance (5-10 min)

```bash
# 1. File type and architecture
file binary
# Output: ELF 64-bit LSB executable, x86-64

# 2. Check protections
checksec --file=binary
# NX, PIE, ASLR, Canaries?

# 3. Find interesting strings
strings binary | grep -E 'flag|/bin/sh|win'

# 4. Quick dynamic test
./binary
# Understand input/output behavior
```

### Phase 2: Static Analysis (10-20 min)

```bash
# 1. Decompile (choose one)
ghidra binary          # GUI, comprehensive
ida binary             # Professional
radare2 binary         # CLI

# 2. Identify vulnerability
# Look for: gets(), strcpy(), scanf("%s"), no bounds checking
```

### Phase 3: Dynamic Analysis (10-30 min)

```bash
# 1. Library call tracing
ltrace ./binary
# See strcmp(), system(), etc.

# 2. Debugging
gdb ./binary
# Set breakpoints, examine memory, find crash offset
```

### Phase 4: Exploit Development (20-60 min)

```python
# 1. Find offset (if buffer overflow)
pattern = cyclic(200)
offset = cyclic_find(crash_value)

# 2. Build exploit
payload = b'A' * offset + p64(target)

# 3. Test locally, then remotely
```

## Decision Tree: Which Technique?

**Check protections first** (`checksec`):

```
NX enabled?
├─ Yes → Use ROP (no shellcode on stack)
│  ├─ PIE enabled?
│  │  ├─ Yes → Need information leak
│  │  └─ No → Direct ROP chain
│  └─ Canary enabled?
│     ├─ Yes → Leak or bypass canary
│     └─ No → Standard buffer overflow
└─ No → Can inject shellcode
```

**Common vulnerability patterns:**
- `gets(buf)` → Buffer overflow
- `printf(user_input)` → Format string
- Uninitialized pointer → Information leak
- `malloc/free` bugs → Heap exploitation

## Tool Selection Guide

| Task | Best Tool | Alternative |
|------|-----------|-------------|
| Check protections | checksec | readelf -l |
| Find strings | strings | rabin2 -z |
| Disassemble | objdump -d | radare2 |
| Decompile | Ghidra | IDA, Binary Ninja |
| Debug | gdb/pwndbg | radare2 |
| Trace library calls | ltrace | frida |
| Trace syscalls | strace | - |
| Find ROP gadgets | ropper | ROPgadget |
| Exploit framework | pwntools | - |

## Common CTF Patterns

### Pattern 1: ret2win
Binary has a `win()` function that prints flag:
```python
payload = b'A' * offset + p64(exe.sym['win'])
```

### Pattern 2: ret2libc (PIE disabled)
```python
# ROP to system("/bin/sh")
payload = b'A' * offset
payload += p64(pop_rdi) + p64(binsh) + p64(exe.plt['system'])
```

### Pattern 3: Leak → Calculate → Exploit
```python
# Stage 1: Leak libc
rop.puts(exe.got['puts'])
rop.main()
# Stage 2: Calculate and exploit
libc.address = leaked - libc.sym['puts']
rop.system(binsh)
```

## Quick Reference Cheatsheets

**pwntools basics**: See `references/pwntools_cheatsheet.md`
**gdb commands**: See `references/gdb_cheatsheet.md`
**Common one-liners**: See `references/oneliners.md`

## Troubleshooting Guide

**Exploit crashes immediately**
→ Check offset with cyclic pattern

**Works locally, fails remotely**
→ Different libc version, check addresses

**Segfault in movaps**
→ Stack alignment, add `ret` gadget

**Shell opens but closes**
→ Need interactive() or keep-alive

## Resources

- **Workflow**: [references/WORKFLOW.md](references/WORKFLOW.md) - Step-by-step detailed process
- **Recon**: [references/RECONNAISSANCE.md](references/RECONNAISSANCE.md) - Complete recon checklist
- **Tools**: [references/TOOLS_OVERVIEW.md](references/TOOLS_OVERVIEW.md) - When to use which tool
- **Cheatsheets**: [references/cheatsheets/](references/cheatsheets/) - Quick references
