from veracode_api_py import Users, Teams
from veracode_api_py.apihelper import APIHelper

def add_user_to_team(user, team_id, team_name):
    print(f"Adding user {user['email_address']} to team {team_name}...")
    updated_teams = user.get("teams", [])
    updated_teams.append({"team_id": team_id})
    update_data = {
        "teams": [{"team_id": team["team_id"]} for team in updated_teams]
    }
    Users().update(user["user_id"], update_data)
    print(f"User {user['email_address']} added to team {team_name}.")

def main():
    user_list_location = input("Enter location of user list file: ")
    try:
        with open(user_list_location, 'r') as f:
            user_list = f.readlines()
    except FileNotFoundError:
        print(f"File not found: {user_list_location}")
        return

    print("Reading available teams...")
    teams = Teams().get_all()
    selected_team = -1
    has_selected_team = False
    print("Available teams:")
    for i, team in enumerate(teams, start=1):
        print(f"{i}. {team['team_name']}")

    while not has_selected_team:
        selected_team = input("Select team to use: ")
        if selected_team.isdigit() and 1 <= int(selected_team) <= len(teams):
            has_selected_team = True
        else:
            print("Invalid selection. Please try again.")
    
    team = teams[int(selected_team) - 1]
    team_id = team["team_id"]
    team_name = team["team_name"]
    skipped_users = []

    for user_email in user_list:
        user_email = user_email.strip()
        if not user_email:
            print("Skipping empty line...")
            continue
        print(f"Processing user: {user_email}")

        users = APIHelper()._rest_paged_request("api/authn/v2/users/notinteam","GET","users",{"search_term": user_email, "team_id": team_id})

        if not users:
            print(f"User with email {user_email} not found.")
            skipped_users.append(user_email)
            continue
        for user in users:
            print(f"Found user: {user['email_address']} (ID: {user['user_id']})")
            full_user = Users().get(user["user_id"])
            add_user_to_team(full_user, team_id, team_name)

    print("Process completed.")
    print("Skipped users:")
    for skipped_user in skipped_users:
        print(f" - {skipped_user}")


if __name__ == "__main__":
    main()