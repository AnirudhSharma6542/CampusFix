    issues.append(issue)
    save_data(ISSUES_FILE, list(issue.keys()), issues)
    print("Issue saved. Priority score:", priority(issue))


def view_issues(issues):
    if not issues:
        print("No issues reported yet.")
        return
    for issue in sorted(issues, key=priority, reverse=True):
        print(f'ID {issue["id"]} | Score {priority(issue)} | {issue["location"]} | '
              f'{issue["category"]} | {issue["description"]}')


def add_item(items):
    kind = input("Missing or found? (M/F): ").strip().upper()
    if kind not in ("M", "F"):
        print("Please enter M or F.")
        return
    item = {
        "id": next_id(items),
        "date": date.today().isoformat(),
        "kind": "Missing" if kind == "M" else "Found",
        "name": get_text("Item name: ").lower(),
        "category": get_text("Category: ").lower(),
        "location": get_text("Location: ").lower(),
        "description": get_text("Description: ").lower()
    }
    items.append(item)
    save_data(ITEMS_FILE, list(item.keys()), items)
    print("Item saved.")


def find_matches(items):
    missing = [item for item in items if item["kind"] == "Missing"]
    found = [item for item in items if item["kind"] == "Found"]
    if not missing or not found:
        print("Add at least one missing item and one found item first.")
        return

    matches = 0
    for lost in missing:
        for item in found:
            same_category = lost["category"] == item["category"]
            same_place = lost["location"] == item["location"]
            same_name_words = set(lost["name"].split()) & set(item["name"].split())
            if same_category and (same_place or same_name_words):
                print(f'Possible match: "{lost["name"]}" and "{item["name"]}"')
                print("Found at:", item["location"])
                print("Please verify the item in person.")
                matches += 1
    if matches == 0:
        print("No possible matches found.")


def show_summary(issues):
    open_issues = [issue for issue in issues if issue["status"] == "Open"]
    if not open_issues:
        print("No open issues.")
        return
    print("Open issues by location:")
    for place in sorted(set(issue["location"] for issue in open_issues)):
        count = sum(issue["location"] == place for issue in open_issues)
        print(f"{place}: {count}")
    print("Open issues by category:")
    for category in sorted(set(issue["category"] for issue in open_issues)):
        count = sum(issue["category"] == category for issue in open_issues)
        print(f"{category}: {count}")


def main():
    issues = load_data(ISSUES_FILE)
    items = load_data(ITEMS_FILE)
    while True:
        print("\n===== CAMPUSFIX =====")
        print("1. Report a campus issue")
        print("2. View issues by priority")
        print("3. Add a missing/found item")
        print("4. Find possible lost-and-found matches")
        print("5. View open-issue summary")
        print("6. Exit")
        choice = input("Choose 1-6: ").strip()

        if choice == "1":
            report_issue(issues)
        elif choice == "2":
            view_issues(issues)
        elif choice == "3":
            add_item(items)
        elif choice == "4":
            find_matches(items)
        elif choice == "5":
            show_summary(issues)
        elif choice == "6":
            save_data(ISSUES_FILE, ["id", "date", "location", "category", "description", "urgency", "risk", "status"], issues)
            save_data(ITEMS_FILE, ["id", "date", "kind", "name", "category", "location", "description"], items)
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
