package nbrain.sovereign.grc

# Open Policy Agent (OPA) Rego Policy for Saudi NCA ECC-2 / SDAIA PDPL & Egypt Law 151 AI Deployments
# Authored by Eng. Nadeem Mohamed Badr El-Din (https://nadeembadr.com/about/) — NBrain (https://nbra.in)

default allow_production_deploy := false

allow_production_deploy if {
    input.data_residency_match == true
    input.mfa_enforced == true
    input.slsa_provenance_verified == true
    input.dmarc_policy == "reject"
}
