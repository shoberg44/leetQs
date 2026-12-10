first_line = input().split()
people_count = int(first_line[0])
skill_count = int(first_line[1])

person_skill_masks = []
people_by_skill = [[] for _ in range(skill_count)]

# put skills into a bit array
for person_index in range(people_count):
    person_skill_count = int(input())
    person_skills = [int(skill_text) for skill_text in input().split()]
    person_skill_mask = 0
    # set the bit for each skill this person has
    for skill_index in person_skills:
        person_skill_mask |= 1 << skill_index
        people_by_skill[skill_index].append(person_index)
    person_skill_masks.append(person_skill_mask)

# set lowest skill_count bits set to 1
all_skills_mask = (1 << skill_count) - 1

required_team_members = set()
covered_skills_mask = 0

# find the people requiired in the set
found_required_member = True
while found_required_member and covered_skills_mask != all_skills_mask:
    found_required_member = False
    # scan uncovered skills those held by only one person
    for skill_index in range(skill_count):
        if (covered_skills_mask >> skill_index) & 1:
            continue
        if len(people_by_skill[skill_index]) == 1:
            only_person_index = people_by_skill[skill_index][0]
            required_team_members.add(only_person_index)
            covered_skills_mask |= person_skill_masks[only_person_index]
            found_required_member = True

# holds the skills we still need
required_skills_mask = covered_skills_mask

# keep still needed people who cover at least one skill
remaining_people_to_search = [
    person_index
    for person_index in range(people_count)
    if person_skill_masks[person_index] & ~covered_skills_mask  # if not already covered
]

optional_team_members = []
# add the person covering the most uncovered skills
while covered_skills_mask != all_skills_mask:
    best_person_index = -1
    best_gained_skill_count = 0
    # count how many uncovered skills each candidate adds
    for person_index in remaining_people_to_search:
        gained_skill_count = (person_skill_masks[person_index] & ~covered_skills_mask).bit_count()
        if gained_skill_count > best_gained_skill_count:
            best_gained_skill_count = gained_skill_count
            best_person_index = person_index
    optional_team_members.append(best_person_index)
    covered_skills_mask |= person_skill_masks[best_person_index]

# drop redundent greedy picks
current_member_position = 0
while current_member_position < len(optional_team_members):
    # snapshot of current non-required without current member so we can see if we can remove it
    other_members_skills_mask = required_skills_mask
    # combine skills of every other optional member
    for other_member_position, other_person_index in enumerate(optional_team_members):
        if other_member_position != current_member_position:
            other_members_skills_mask |= person_skill_masks[other_person_index]

    # test if still valid
    if other_members_skills_mask == all_skills_mask:
        optional_team_members.pop(current_member_position)
    else:
        current_member_position += 1

final_team_members = sorted(required_team_members | set(optional_team_members))
print(len(final_team_members))
print(" ".join(str(person_index) for person_index in final_team_members))
