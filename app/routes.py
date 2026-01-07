from flask import Blueprint, render_template, request
from pipeline import run_pipeline

main = Blueprint("main", __name__)


@main.route("/", methods=["GET", "POST"])
def dashboard():
    scenario = request.form.get("scenario", "normal")
    service_level = float(request.form.get("service_level", 0.95))
    lead_time = int(request.form.get("lead_time", 7))
    demand_surge = float(request.form.get("demand_surge", 0.25))

    results = run_pipeline(
        scenario=scenario,
        service_level=service_level,
        lead_time_days=lead_time,
        demand_surge_pct=demand_surge
    )

    return render_template(
        "index.html",
        results=results,
        scenario=scenario,
        service_level=service_level,
        lead_time=lead_time,
        demand_surge=demand_surge
    )
