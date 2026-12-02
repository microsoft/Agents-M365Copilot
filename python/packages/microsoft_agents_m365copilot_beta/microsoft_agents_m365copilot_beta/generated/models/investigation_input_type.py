from enum import Enum

class InvestigationInputType(str, Enum):
    DefenderIncidentId = "defenderIncidentId",
    DefenderAlertId = "defenderAlertId",
    DefenderThreatIntelligenceId = "defenderThreatIntelligenceId",
    AzureSubscriptionId = "azureSubscriptionId",
    AzureIdentityId = "azureIdentityId",
    Keyword = "keyword",
    UnknownFutureValue = "unknownFutureValue",
    DefenderTriageAlertId = "defenderTriageAlertId",
    EntraUserId = "entraUserId",
    Target = "target",
    TargetExclusions = "targetExclusions",
    BreakGlassExclusions = "breakGlassExclusions",
    AttackCategory = "attackCategory",
    ActionApproval = "actionApproval",
    CodeAnalysis = "codeAnalysis",
    Authentication = "authentication",
    CustomHeader = "customHeader",

