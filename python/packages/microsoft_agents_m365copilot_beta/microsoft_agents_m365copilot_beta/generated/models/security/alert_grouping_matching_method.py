from enum import Enum

class AlertGroupingMatchingMethod(str, Enum):
    AllEntities = "allEntities",
    RuleOnly = "ruleOnly",
    Selected = "selected",
    UnknownFutureValue = "unknownFutureValue",

