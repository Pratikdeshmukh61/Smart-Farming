# ... existing code ...
# Inside the main() function, after getting prediction:

                # Get the predicted class and confidence
                predicted_class, confidence = get_plant_disease_label(prediction, class_names)
                
                # Get detailed disease information
                disease_info = PLANT_DISEASES[predicted_class]
                
                # Display results
                st.subheader("Analysis Results")
                st.write(f"**Detected Condition:** {disease_info['name']}")
                st.write(f"**Confidence:** {confidence * 100:.2f}%")
                
                st.subheader("Disease Information")
                st.write(f"**Symptoms:**")
                st.write(disease_info['symptoms'])
                
                st.subheader("Treatment Solutions:")
                for solution in disease_info['solutions']:
                    st.write(f"• {solution}")
# ... existing code ...