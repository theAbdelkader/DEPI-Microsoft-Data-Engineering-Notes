# Optional Airflow 2.x illustration, simulated input. No external connections.
from datetime import datetime, timezone
from airflow.decorators import dag, task

@dag(schedule_interval=None, start_date=datetime(2025,1,1,tzinfo=timezone.utc), catchup=False)
def orders_training():
    @task
    def customers():
        return {'1':'Cairo','2':'Giza'}

    @task
    def payments():
        return [['1',120],['2',80],['1',80]]

    @task
    def reconcile(reference, rows):
        totals = {}
        for key, amount in rows:
            city = reference[key]
            totals[city] = totals.get(city,0)+amount
        if sum(totals.values()) != 280:
            raise ValueError('total mismatch')
        return totals

    @task
    def publish(totals):
        print(totals)

    publish(reconcile(customers(), payments()))

training_dag = orders_training()
