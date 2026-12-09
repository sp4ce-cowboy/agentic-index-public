# Privacy

What personal content may live in this index, and the register of privacy and security risks.

## The rule

- The index syncs to the owner's devices and a private backup repository. **Access to the
  repository is access to everything in it**, including `private/`.
- Outside `private/`: no personal content. Point to where it lives instead.
- Inside `private/`: short summaries, each with a **source key** that says where it came from
  (e.g. `notes:2026-03-02`), so it can be checked or deleted at the source.
- Never: secrets, other people's personal data, full transcripts.

## Register

### P1. Making a repository public
- **Risk:** history keeps every file ever committed; commit trailers and author lines carry
  emails, device names and session IDs.
- **Rule:** never switch an existing private repository to public. Make a sanitized copy with a
  fresh history: copy the working tree only, scan it (names, emails, home paths, device names,
  keys, personal notes), commit once under a public identity, review with the owner, then publish.

### P2. Outside agents with access
- **Risk:** a vendor agent with read access to the repository reads `private/` too.
- **Rule:** give outside agents a fork or a filtered copy, or accept the risk explicitly and
  record that decision here.

### P3. Session IDs
- Session IDs name local transcript files; they are pointers, not keys. The transcripts stay on
  the machine and are never copied into the index.
