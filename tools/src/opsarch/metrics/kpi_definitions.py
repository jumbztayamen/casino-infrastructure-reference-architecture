KPI_DEFINITIONS = {
    "MTTR": {
        "description": "Mean Time To Repair (minutes)",
        "formula": "total_time_to_repair / number_of_incidents"
    },
    "MTTD": {
        "description": "Mean Time To Detect (minutes)",
        "formula": "total_time_to_detect / number_of_incidents"
    },
    "availability": {
        "description": "Availability percentage",
        "formula": "(total_time - downtime) / total_time * 100"
    },
    "change_failure_rate": {
        "description": "Percent of changes resulting in rollback or incident",
        "formula": "failed_changes / total_changes * 100"
    },
    "incident_recurrence_rate": {
        "description": "Rate of repeated incidents for same class",
        "formula": "repeat_incidents / total_incidents * 100"
    }
}
