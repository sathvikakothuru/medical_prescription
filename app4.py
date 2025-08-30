import streamlit as st
import requests

# --- PART 1: TITLE AND DESCRIPTION ---
st.title("AI Medical Prescription Verification")
st.markdown("This project helps verify prescriptions and suggests alternative medications.")

# --- PART 2: USER INPUT (THE FORM) ---
st.header("Enter Drug Information")
drug_name = st.text_input("Enter a drug name:", "")
user_age = st.number_input("Enter patient's age:", min_value=0, max_value=120, value=25)

# Conceptual field for Drug Interaction feature
st.markdown("---")
st.subheader("Drug Interaction Checker")
drug_to_check_for_interaction = st.text_input("Enter a second drug to check for interactions:", "")

# Conceptual button for Alternative Medication
st.markdown("---")
st.subheader("Alternative Medication Suggestions")
st.info("Note: This feature requires a specialized AI model.")
suggest_alternative = st.button("Suggest Alternative Medication")

# --- PART 3: BUTTON TO TRIGGER SEARCH ---
if st.button("Verify Drug"):
    if drug_name:
        st.subheader(f"Searching for information on: **{drug_name}**")
        
        # --- PART 4: ACCESSING DATA FROM THE INTERNET (OPENFDA API) ---
        search_url = f"https://api.fda.gov/drug/ndc.json?search=brand_name:{drug_name}&limit=1"
        
        try:
            response = requests.get(search_url)
            
            if response.status_code == 200:
                data = response.json()
                
                # --- PART 5: DISPLAYING THE RESULTS ---
                if 'results' in data and len(data['results']) > 0:
                    drug_info = data['results'][0]
                    
                    st.success("Drug found! Here is some information:")
                    st.json(drug_info)
                    
                    st.markdown("---")
                    st.subheader("Key Drug Details")
                    
                    # Display Active Ingredients
                    if 'active_ingredients' in drug_info and len(drug_info['active_ingredients']) > 0:
                        st.markdown("**Active Ingredients:**")
                        for ingredient in drug_info['active_ingredients']:
                            if 'name' in ingredient and 'strength' in ingredient:
                                st.write(f"- {ingredient['name']} ({ingredient['strength']})")
                    else:
                        st.write("**Active Ingredients:** Not available")

                    # Display Dosage Form
                    if 'dosage_form' in drug_info:
                        st.write(f"**Dosage Form:** {drug_info['dosage_form']}")
                    else:
                        st.write("**Dosage Form:** Not available")

                    # Display Marketing Category
                    if 'marketing_category' in drug_info:
                        st.write(f"**Marketing Category:** {drug_info['marketing_category']}")
                    else:
                        st.write("**Marketing Category:** Not available")
                    
                    st.markdown("---")
                    st.subheader("Packaging Information")
                    if 'packaging' in drug_info and len(drug_info['packaging']) > 0:
                        first_packaging_item = drug_info['packaging'][0]
                        if 'description' in first_packaging_item:
                            st.write(f"**Description:** {first_packaging_item['description']}")
                        else:
                            st.write("**Description:** Not available")
                    else:
                        st.write("No packaging information available.")
                    
                    st.markdown("---")
                    st.subheader("Dosage Information")
                    # Conceptual Age-based Dosage Feature
                    if user_age < 12:
                        st.warning(f"Based on age {user_age}, a lower dosage may be required. Consult a pediatrician.")
                    elif user_age >= 65:
                        st.warning(f"Based on age {user_age}, a reduced dosage may be required for older adults. Consult a physician.")
                    else:
                        st.info(f"Age {user_age} falls within the typical adult range. Dosage should be determined by a healthcare professional.")

                    # --- CONCEPTUAL FEATURE IMPLEMENTATION (PLACEHOLDERS) ---

                    # Drug Interaction Checker Logic
                    if drug_to_check_for_interaction:
                        st.markdown("---")
                        st.subheader("Drug Interaction Report")
                        # Here, you would call a dedicated API or internal function
                        # to check for interactions between drug_name and drug_to_check_for_interaction
                        
                        # --- Placeholder Logic ---
                        if (drug_name.lower() == 'warfarin' and drug_to_check_for_interaction.lower() == 'aspirin') or \
                           (drug_name.lower() == 'aspirin' and drug_to_check_for_interaction.lower() == 'warfarin'):
                            st.error("⚠️ **Potential Major Interaction:** Increased risk of bleeding.")
                        elif (drug_name.lower() == 'simvastatin' and drug_to_check_for_interaction.lower() == 'clarithromycin') or \
                             (drug_name.lower() == 'clarithromycin' and drug_to_check_for_interaction.lower() == 'simvastatin'):
                            st.warning("⚠️ **Potential Moderate Interaction:** Increased risk of muscle damage.")
                        else:
                            st.success("✅ No significant interactions found in a preliminary check.")
                        # --- End of Placeholder Logic ---
                        
                else:
                    st.warning("Drug not found in the database. Please check the spelling.")
            else:
                st.error(f"Error accessing the API. Status code: {response.status_code}")
        
        except requests.exceptions.RequestException as e:
            st.error(f"Failed to connect to the API. Check your internet connection. Error: {e}")
    else:
        st.warning("Please enter a drug name to proceed.")

# --- PART 6: ADDING A FOOTER ---
st.markdown("---")
st.markdown("<sub>*Powered by Streamlit and OpenFDA API*</sub>", unsafe_allow_html=True)
