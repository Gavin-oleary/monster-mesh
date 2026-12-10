# Fire Giant: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | giant / H / 9 |
| Statblocks | MM /monster/140, XMM /monster/153 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 549 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 274.5 cm (space 15 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Very broad, bulky, almost dwarf-like build; coal-black skin, flame-orange or red hair and red eyes. `[fire-giant.lore.01]`
- Wears flame-coloured or singed black clothing and armour forged from steel or dragon scales. `[fire-giant.lore.02]`
- 5.5e: broad frames, skin in rock-like shades, hair like flame. `[fire-giant.lore.03]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.fire_giant.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_greatsword | attack | required | action:Greatsword |
| attack_rock | attack | required | action:Rock |
| attack_flame_sword | attack | required | action:Flame Sword |
| attack_hammer_throw | attack | required | action:Hammer Throw |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Opens a fight by hurling rocks heated in fire or lava, then closes in with large, often flame-enchanted swords. `[fire-giant.lore.05]`
- Disciplined, trained soldiers and shrewd tacticians rather than wild brutes; prize bravery above all. `[fire-giant.lore.06]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
