# Neh-thalggu: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / L / 4 |
| Statblocks | BAM /monster/40 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 300 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Bloated yellow-orange body on crab-like legs with many short tentacles and four yellow eyes. `[neh-thalggu.lore.01]`
- A large toothed maw; lumps on the head hold collected brains. `[neh-thalggu.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.neh_thalggu.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_extract_brain | attack | required | action:Extract Brain |
| attack_mind_blast | attack | required | action:Mind Blast |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Brain collector: hunts sentient creatures to harvest their brains. `[neh-thalggu.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
