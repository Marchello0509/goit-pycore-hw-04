def parse_user_input(user_input: str) -> tuple[str, ...]:
    if not user_input.strip():
        return ("",)

    cmd, *args = user_input.split()
    cmd = cmd.lower()
            
    return cmd, *args