# Task Projects API

Base prefixes:
- `/task-projects`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /task-projects | `task-projects` whitelist | List Task Projects | [get_task-projects.md](get_task-projects.md) |
| POST | /task-projects | `task-projects` whitelist | Create Task Project | [post_task-projects.md](post_task-projects.md) |
| GET | /task-projects/active | `task-projects` whitelist | List Active Task Projects | [get_task-projects_active.md](get_task-projects_active.md) |
| DELETE | /task-projects/{project_id} | `task-projects` whitelist | Delete Task Project | [delete_task-projects_{project_id}.md](delete_task-projects_{project_id}.md) |
| GET | /task-projects/{project_id} | `task-projects` whitelist | Get Task Project | [get_task-projects_{project_id}.md](get_task-projects_{project_id}.md) |
| PUT | /task-projects/{project_id} | `task-projects` whitelist | Update Task Project Route | [put_task-projects_{project_id}.md](put_task-projects_{project_id}.md) |
