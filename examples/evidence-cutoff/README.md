# Which assessments were available when HG-100 shipped?

A customer asks for evidence as of June 12. A follow-up assessment arrived on June 18. Should the earlier review include it?

Run these commands from this directory using Python 3.9 or later. The exercise uses only the standard library and reads a [fictional fixture](fixture.json) offline.

```sh
python3 review.py
python3 review.py --later
python3 -m unittest -v
```

Compare [June 12](expected.txt) with [June 20](alternate.txt). Both cutoffs are at 18:00 UTC. The first selection includes the June 11 assessment. The later selection also includes the June 18 follow-up. Both use SBOM revision 3, sealed with HG-100 release 1.4.2 on June 10.

The [selection code](review.py) checks the release, revision, current read access and the time each assessment became available. Try changing the second record’s `readable` field to `false` in a copy. Even the later cutoff will exclude it.

This exercise shows what the available records support. A cutoff cannot establish what people knew or recover missing records. In the workspace, convert UTC to local time before previewing the selection.

[Read the release evidence use case](https://embedharbor.com/resources/use-cases/reconstruct-release-evidence/)
