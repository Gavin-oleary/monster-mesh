# Ogre: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | giant / L / 2 |
| Statblocks | MM /monster/294, XMM /monster/327 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 305 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 152.5 cm (space 10 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Hulking giant-kin with a heavily muscled body and an oversized head. `[ogre.lore.01]`
- Dresses in animal pelts; may wear a loincloth of a victim's skin and a necklace of leftover bones. `[ogre.lore.02]`
- Some ogres carry marks of the land that spawned them: rocky calluses, mossy growths or frost scars. `[ogre.lore.03]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.ogre.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_greatclub | attack | required | action:Greatclub |
| attack_javelin | attack | required | action:Javelin |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Quick tempered; any slight sets off a smashing tantrum that lasts until nothing is left to break. `[ogre.lore.06]`
- Fights with uprooted trees as clubs and stone-tipped javelins; prefers ambush and weight of numbers. `[ogre.lore.07]`
- Carries a rough sack on raids and stuffs it with loot of any value, from helmets to a live pig. `[ogre.lore.08]`

## Open conflicts

- weight

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
