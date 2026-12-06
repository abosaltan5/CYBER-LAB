XP_REWARDS = {
    "lesson": 50,
    "quiz_pass": 30,
    "lab": 40
}

XP_PER_LEVEL = 100


def calculate_level(total_xp):
    total_xp = max(0, int(total_xp))
    return (total_xp // XP_PER_LEVEL) + 1


def calculate_progress(total_xp):
    total_xp = max(0, int(total_xp))
    return total_xp % XP_PER_LEVEL


def get_xp_reward(activity):
    return XP_REWARDS.get(activity, 0)


def add_xp(current_xp, activity):
    current_xp = max(0, int(current_xp))
    reward = get_xp_reward(activity)
    new_xp = current_xp + reward

    return {
        "old_xp": current_xp,
        "earned_xp": reward,
        "total_xp": new_xp,
        "level": calculate_level(new_xp),
        "progress": calculate_progress(new_xp)
    }


def get_progress_summary(total_xp):
    total_xp = max(0, int(total_xp))
    level = calculate_level(total_xp)
    progress = calculate_progress(total_xp)

    return {
        "total_xp": total_xp,
        "level": level,
        "progress": progress,
        "xp_to_next_level": XP_PER_LEVEL - progress
    }
