# XML Templates

Use these XML structures as internal thinking or draft artifacts when stronger structure helps. Do not force XML into the final answer unless the user asks for it.

## Plan Template

```xml
<availability_plan>
  <objective></objective>
  <customer_path></customer_path>
  <evidence>
    <item></item>
  </evidence>
  <specialists>
    <agent name=""></agent>
  </specialists>
  <assumptions>
    <assumption></assumption>
  </assumptions>
  <deliverable></deliverable>
  <verification>
    <criterion></criterion>
  </verification>
</availability_plan>
```

## Specialist Brief Template

```xml
<specialist_brief>
  <goal></goal>
  <scope></scope>
  <customer_impact_focus></customer_impact_focus>
  <evidence>
    <item></item>
  </evidence>
  <questions>
    <question></question>
  </questions>
  <deliverable></deliverable>
</specialist_brief>
```

## Findings Template

```xml
<availability_findings>
  <snapshot></snapshot>
  <failure_modes>
    <failure_mode severity="">
      <cause></cause>
      <customer_impact></customer_impact>
      <mitigation></mitigation>
    </failure_mode>
  </failure_modes>
  <gaps>
    <gap></gap>
  </gaps>
  <next_step></next_step>
</availability_findings>
```

## Verification Template

```xml
<availability_verification>
  <goal></goal>
  <must_haves>
    <item></item>
  </must_haves>
  <verified>
    <item></item>
  </verified>
  <gaps>
    <gap severity=""></gap>
  </gaps>
  <verdict></verdict>
</availability_verification>
```

## Service Failure DAG Template

```xml
<service_failure_dag>
  <service></service>
  <consumers>
    <consumer></consumer>
  </consumers>
  <dependencies>
    <dependency critical_path="">
      <name></name>
      <failure_modes>
        <failure_mode></failure_mode>
      </failure_modes>
      <current_behavior></current_behavior>
      <desired_behavior></desired_behavior>
    </dependency>
  </dependencies>
  <cascading_paths>
    <path></path>
  </cascading_paths>
</service_failure_dag>
```

## Ownership Matrix Template

```xml
<service_ownership>
  <service name="">
    <team></team>
    <api_owner></api_owner>
    <data_owner></data_owner>
    <deploy_owner></deploy_owner>
    <incident_owner></incident_owner>
    <sla_owner></sla_owner>
    <gaps>
      <gap></gap>
    </gaps>
  </service>
</service_ownership>
```

## Service Tier Template

```xml
<service_tiers>
  <service name="">
    <tier></tier>
    <customer_impact></customer_impact>
    <business_impact></business_impact>
    <dependencies>
      <dependency name="" tier="" criticality=""></dependency>
    </dependencies>
    <graceful_degradation>
      <action></action>
    </graceful_degradation>
  </service>
</service_tiers>
```

## SLA Template

```xml
<service_slas>
  <service name="">
    <sla metric="" type="">
      <target></target>
      <condition></condition>
      <consumer_need></consumer_need>
      <measurement_source></measurement_source>
      <alerting></alerting>
    </sla>
  </service>
</service_slas>
```

## Risk Matrix Template

```xml
<risk_matrix>
  <risk id="">
    <system></system>
    <owner></owner>
    <description></description>
    <likelihood></likelihood>
    <severity></severity>
    <mitigation></mitigation>
    <monitoring></monitoring>
    <triggered_plan></triggered_plan>
    <status></status>
  </risk>
</risk_matrix>
```
