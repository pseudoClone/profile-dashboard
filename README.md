# GitHub Dashboard and Projects

<p align="center"><img src="./static/publicPort.png" alt="Description" width="850"></p>

+ For recreating this, clone the repo and run `uv sync` (Assuming you have uv in your machine)
+ Create a superuser as it comes in handy: `uv run manage.py createsuperuser`. Check out the admin panel and insert into tables some values.

 Create you .env file like this in the project root:
``` env
SECRET_KEY="<[1]>"
DEBUG=True
GITHUB_CLIENT_SECRET="<[2]>"
GITHUB_CLIENT_ID="<[3]>"
```
> [1] Go to [better auth](https://better-auth.com/docs/installation) and click on generate secret

> [2] Login to GitHub and go to [GitHub Profile developers settings](https://github.com/settings/developers) and create a new OAuth App and paste the secret. Keep whatever Application Name you want. But for local development (i.e `DEBUG=True`), keep the Homepage URL: `127.0.0.1/`. For the first sign up/login you will be prompted for authorization by GitHub.

> [3] Same as [2](#L15) but copy the ID.


+ Activate the virtual environment and run `uv run ./manage.py makemigrations` followed by `uv run manage.py migrate`
+ Run and check you