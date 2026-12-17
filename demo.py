import json
from pathlib import Path

STAGES = ["Первое касание", "Уточнение потребности", "Предложение",
          "Согласование", "Договор заключён"]
DATA = Path("demo-deals.json")


def advance(deal, contract=""):
    stage = deal["stage"] + 1
    if stage >= len(STAGES):
        raise ValueError("Сделка завершена")
    if stage == len(STAGES) - 1 and not contract.strip():
        raise ValueError("Укажите номер договора")
    deal["stage"] = stage
    deal["history"].append(STAGES[stage])
    if contract:
        deal["contract"] = contract.strip()


if __name__ == "__main__":
    deal = {"client": "Учебный клиент", "stage": 0, "history": [STAGES[0]]}
    for _ in range(3):
        advance(deal)
    advance(deal, "DEMO-001")
    DATA.write_text(json.dumps(deal, ensure_ascii=False, indent=2), encoding="utf-8")
    print(" -> ".join(deal["history"]))
