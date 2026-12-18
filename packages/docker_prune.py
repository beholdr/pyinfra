from pyinfra.api import deploy
from pyinfra.operations import crontab


@deploy('Docker prune')
def docker_prune_setup():
    crontab.crontab(
        name="Image prune crontab",
        cron_name="docker-image-prune",
        command="docker image prune --all --filter 'until=168h' --force >/dev/null 2>&1",
        hour="3",
        minute="0",
    )

    crontab.crontab(
        name="Builder prune crontab",
        cron_name="docker-builder-prune",
        command="docker builder prune --force --keep-storage 5GB >/dev/null 2>&1",
        hour="3",
        minute="5",
    )
