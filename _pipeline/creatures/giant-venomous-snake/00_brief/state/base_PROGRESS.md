# giant-venomous-snake / base — production progress

| Stage | Status | Version | Blocker |
|---|---|---|---|
| intake | approved | 1 | — |
| bible_draft | approved | 1 | — |
| look_canon | not_started | — | — |
| ref_gapfill | not_started | — | ref_gapfill requires approved look_canon; current status: not_started |
| references | not_started | — | references requires approved ref_gapfill; current status: not_started |
| route_select | not_started | — | route_select requires approved references; current status: not_started |
| mesh_source | not_started | — | mesh_source requires approved route_select; current status: not_started |
| mesh_finish | not_started | — | mesh_finish requires approved mesh_source; current status: not_started |
| rig | not_started | — | rig requires approved mesh_finish; current status: not_started |
| motion_proof | not_started | — | motion_proof requires approved rig; current status: not_started |
| export | not_started | — | export requires approved motion_proof; current status: not_started |
| unreal_stage | not_started | — | unreal_stage requires approved export; current status: not_started |
| asot_handoff | not_started | — | asot_handoff requires approved unreal_stage; current status: not_started |

Outstanding review decisions:
- look_canon: edition_choice, silhouette, palette
- mesh_finish: silhouette_match, surface_detail, material_read, scale
- motion_proof: locomotion, attacks, reactions
- unreal_stage: scale_vs_player, lighting, collision

Next action: look_canon / not_started

Artifact locations:
- intake / creature_stub: `Z:\creatures-monsters\_pipeline\creatures\giant-venomous-snake\00_brief\intake\base\v001\creature_stub.json`
- intake / statblock_pins: `Z:\creatures-monsters\_pipeline\creatures\giant-venomous-snake\00_brief\intake\base\v001\statblock_pins.json`
- bible_draft / creature_json: `Z:\creatures-monsters\_pipeline\creatures\giant-venomous-snake\00_brief\bible\base\v001\creature.json`
- bible_draft / bible_md: `Z:\creatures-monsters\_pipeline\creatures\giant-venomous-snake\00_brief\bible\base\v001\BIBLE.md`
- bible_draft / lore_snapshot: `Z:\creatures-monsters\_pipeline\creatures\giant-venomous-snake\00_brief\bible\base\v001\lore_snapshot.json`

Created and structurally validated artifacts are not visual approval. Stale artifacts cannot unlock dependent stages.
