from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .entity import Entity
    from .policy_evaluation_detail import PolicyEvaluationDetail
    from .resource_policy_decision import ResourcePolicyDecision

from .entity import Entity

@dataclass
class ResourcePolicyEvaluationEvent(Entity, Parsable):
    # The Microsoft Graph API version of the request: v1.0 or beta. Supports $filter (eq).
    api_version: Optional[str] = None
    # The display name of the calling application, resolved when the event is read rather than stored in the raw event.
    app_display_name: Optional[str] = None
    # The application (client) ID of the caller. Supports $filter (eq).
    app_id: Optional[str] = None
    # The number of policies that applied to the request.
    applicable_policies_count: Optional[int] = None
    # The number of policies that triggered an audit.
    audit_policies_count: Optional[int] = None
    # The optional client-provided correlation ID from the client-request-id header, expressed as a GUID. Supports $filter (eq).
    client_request_id: Optional[str] = None
    # The number of policies that triggered a deny decision.
    deny_policies_count: Optional[int] = None
    # The total request duration, in milliseconds.
    duration_ms: Optional[int] = None
    # The number of policies with evaluation, applicability, or loading errors.
    error_policies_count: Optional[int] = None
    # The date and time of policy evaluation, in UTC. Supports $filter (eq, ge, le) and $orderby. The default sort order is descending.
    evaluated_date_time: Optional[datetime.datetime] = None
    # The number of policies evaluated.
    evaluated_policies_count: Optional[int] = None
    # The Azure region or datacenter of the Microsoft Graph instance that served the request.
    location: Optional[str] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The parent operation ID for request correlation, expressed as a GUID. Shared across all child operations of a $batch request. Supports $filter (eq).
    operation_id: Optional[str] = None
    # The policyDecision property
    policy_decision: Optional[ResourcePolicyDecision] = None
    # The per-policy evaluation results. Not returned by default; request with $select=policyDetails or include policyDetails with other selected properties.
    policy_details: Optional[list[PolicyEvaluationDetail]] = None
    # The server-generated Microsoft Graph request ID, expressed as a GUID, for correlation with directory audit logs and support logs. Supports $filter (eq).
    request_id: Optional[str] = None
    # The HTTP method of the request, such as GET, POST, PATCH, or DELETE. Supports $filter (eq).
    request_method: Optional[str] = None
    # The Microsoft Graph request URI with personal data redacted. User identifiers, email addresses, and query parameter values are replaced with {redacted}.
    request_uri: Optional[str] = None
    # The service principal object ID for an app-only request. Supports $filter (eq).
    service_principal_id: Optional[str] = None
    # The target resource identifier from the request URI key segment, expressed as a GUID or key=value for an alternate key. Not set when targetResourceName identifies an OData action. Supports $filter (eq).
    target_resource_id: Optional[str] = None
    # The resource type short name for a CRUD operation, such as user or application, or the binding type and action name for a bound action, such as application/addKey. Supports $filter (eq).
    target_resource_name: Optional[str] = None
    # The Microsoft Entra tenant ID of the organization that owns the resource, expressed as a GUID.
    tenant_id: Optional[str] = None
    # The time spent on side-channel Microsoft Graph reads during evaluation, in milliseconds. This metric isn't currently populated.
    total_fetch_duration_ms: Optional[int] = None
    # The end-to-end policy evaluation time, including side-channel reads, in milliseconds.
    total_policy_evaluation_duration_ms: Optional[int] = None
    # The user object ID for a delegated request. Supports $filter (eq).
    user_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ResourcePolicyEvaluationEvent:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ResourcePolicyEvaluationEvent
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ResourcePolicyEvaluationEvent()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .entity import Entity
        from .policy_evaluation_detail import PolicyEvaluationDetail
        from .resource_policy_decision import ResourcePolicyDecision

        from .entity import Entity
        from .policy_evaluation_detail import PolicyEvaluationDetail
        from .resource_policy_decision import ResourcePolicyDecision

        fields: dict[str, Callable[[Any], None]] = {
            "apiVersion": lambda n : setattr(self, 'api_version', n.get_str_value()),
            "appDisplayName": lambda n : setattr(self, 'app_display_name', n.get_str_value()),
            "appId": lambda n : setattr(self, 'app_id', n.get_str_value()),
            "applicablePoliciesCount": lambda n : setattr(self, 'applicable_policies_count', n.get_int_value()),
            "auditPoliciesCount": lambda n : setattr(self, 'audit_policies_count', n.get_int_value()),
            "clientRequestId": lambda n : setattr(self, 'client_request_id', n.get_str_value()),
            "denyPoliciesCount": lambda n : setattr(self, 'deny_policies_count', n.get_int_value()),
            "durationMs": lambda n : setattr(self, 'duration_ms', n.get_int_value()),
            "errorPoliciesCount": lambda n : setattr(self, 'error_policies_count', n.get_int_value()),
            "evaluatedDateTime": lambda n : setattr(self, 'evaluated_date_time', n.get_datetime_value()),
            "evaluatedPoliciesCount": lambda n : setattr(self, 'evaluated_policies_count', n.get_int_value()),
            "location": lambda n : setattr(self, 'location', n.get_str_value()),
            "operationId": lambda n : setattr(self, 'operation_id', n.get_str_value()),
            "policyDecision": lambda n : setattr(self, 'policy_decision', n.get_enum_value(ResourcePolicyDecision)),
            "policyDetails": lambda n : setattr(self, 'policy_details', n.get_collection_of_object_values(PolicyEvaluationDetail)),
            "requestId": lambda n : setattr(self, 'request_id', n.get_str_value()),
            "requestMethod": lambda n : setattr(self, 'request_method', n.get_str_value()),
            "requestUri": lambda n : setattr(self, 'request_uri', n.get_str_value()),
            "servicePrincipalId": lambda n : setattr(self, 'service_principal_id', n.get_str_value()),
            "targetResourceId": lambda n : setattr(self, 'target_resource_id', n.get_str_value()),
            "targetResourceName": lambda n : setattr(self, 'target_resource_name', n.get_str_value()),
            "tenantId": lambda n : setattr(self, 'tenant_id', n.get_str_value()),
            "totalFetchDurationMs": lambda n : setattr(self, 'total_fetch_duration_ms', n.get_int_value()),
            "totalPolicyEvaluationDurationMs": lambda n : setattr(self, 'total_policy_evaluation_duration_ms', n.get_int_value()),
            "userId": lambda n : setattr(self, 'user_id', n.get_str_value()),
        }
        super_fields = super().get_field_deserializers()
        fields.update(super_fields)
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        super().serialize(writer)
        writer.write_str_value("apiVersion", self.api_version)
        writer.write_str_value("appDisplayName", self.app_display_name)
        writer.write_str_value("appId", self.app_id)
        writer.write_int_value("applicablePoliciesCount", self.applicable_policies_count)
        writer.write_int_value("auditPoliciesCount", self.audit_policies_count)
        writer.write_str_value("clientRequestId", self.client_request_id)
        writer.write_int_value("denyPoliciesCount", self.deny_policies_count)
        writer.write_int_value("durationMs", self.duration_ms)
        writer.write_int_value("errorPoliciesCount", self.error_policies_count)
        writer.write_datetime_value("evaluatedDateTime", self.evaluated_date_time)
        writer.write_int_value("evaluatedPoliciesCount", self.evaluated_policies_count)
        writer.write_str_value("location", self.location)
        writer.write_str_value("operationId", self.operation_id)
        writer.write_enum_value("policyDecision", self.policy_decision)
        writer.write_collection_of_object_values("policyDetails", self.policy_details)
        writer.write_str_value("requestId", self.request_id)
        writer.write_str_value("requestMethod", self.request_method)
        writer.write_str_value("requestUri", self.request_uri)
        writer.write_str_value("servicePrincipalId", self.service_principal_id)
        writer.write_str_value("targetResourceId", self.target_resource_id)
        writer.write_str_value("targetResourceName", self.target_resource_name)
        writer.write_str_value("tenantId", self.tenant_id)
        writer.write_int_value("totalFetchDurationMs", self.total_fetch_duration_ms)
        writer.write_int_value("totalPolicyEvaluationDurationMs", self.total_policy_evaluation_duration_ms)
        writer.write_str_value("userId", self.user_id)
    

