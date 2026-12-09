# Yonsei MLSys website

## Adding a talk
Create `_posts/YYYY-MM-DD-<Title>.md`:

```
---
layout: post
title: "<Title>"
speaker: <member id from _data/members.yml>
---
<h5>
    Name - Lab, Dept, Yonsei University
</h5>

Abstract...

[PPT](<drive link>)
[CV](<link>)

<i>
    Catering Courtesy of <a href="...">Lab</a>
</i>
```

## Members
- Edit `_data/members.yml` (status: `active` / `alumni` / `guest`). Labs live in `_data/labs.yml`.
- After adding or removing a member, run `python3 _scripts/gen_member_pages.py` to (re)create `members/<id>.md`.
- New cycle: flip `status` between `active` and `alumni`.

Built with [Jekyll](https://jekyllrb.com) on the [Lanyon](https://github.com/poole/lanyon) theme (MIT, see LICENSE.md).
