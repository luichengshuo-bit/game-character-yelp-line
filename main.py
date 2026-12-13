import os

SENTENCE = "★☆☆☆☆ \"1/5. Rage-quit before the final boss because he missed a parry. Now I’m frozen mid-air in eternal shame. Thanks, Greg.\""

def main():
    target_dir = "/output"
    target_path = os.path.join(target_dir, "entry.txt")
    
    try:
        os.makedirs(target_dir, exist_ok=True)
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
        print(f"Successfully wrote entry to {target_path}")
    except (PermissionError, OSError):
        fallback_path = "entry.txt"
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
        print(f"Fallback: successfully wrote entry to {fallback_path}")

if __name__ == "__main__":
    main()
