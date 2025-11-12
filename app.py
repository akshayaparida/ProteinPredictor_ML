import gradio as gr
import requests
import json
from src.models.protein_model import ProteinModel
from src.utils.protein_utils import validate_protein_sequence

# Initialize model once
model = ProteinModel()

def predict_protein_embeddings(sequence):
    """Function to predict protein embeddings from sequence"""
    try:
        # Validate the sequence
        is_valid, message = validate_protein_sequence(sequence)
        if not is_valid:
            return f"Error: {message}", None
        
        # Make prediction using local model
        result = model.predict(sequence)
        
        # Format results
        output_text = f"""
        Sequence: {result['sequence'][:50]}{'...' if len(result['sequence']) > 50 else ''}
        Length: {result['length']} amino acids
        Embedding Shape: {result['embedding_shape']}
        Mean Embedding: {result['mean_embedding']:.6f}
        Model Used: {result['model_used']}
        Device: {result['device']}
        """
        
        return output_text, str(result['embedding_shape'])
    
    except Exception as e:
        return f"Error: {str(e)}", None

# Create Gradio interface
with gr.Blocks(title="ProteinPredictor_ML") as demo:
    gr.Markdown("# 🧬 ProteinPredictor_ML")
    gr.Markdown("Real-time protein structure prediction using ESM models")
    
    with gr.Row():
        with gr.Column():
            input_seq = gr.Textbox(
                label="Protein Sequence", 
                placeholder="Enter amino acid sequence (e.g., MKTVRQERLKSIVRILERSKEPVSGAQLAEELSVSRQVIVQDIAYLRSLGYNIVATPRGYVLAGG)",
                lines=3
            )
            submit_btn = gr.Button("Predict Embeddings")
        
        with gr.Column():
            output_text = gr.Textbox(label="Prediction Results", interactive=False, lines=8)
            output_shape = gr.Textbox(label="Embedding Shape", interactive=False)
    
    submit_btn.click(
        fn=predict_protein_embeddings,
        inputs=input_seq,
        outputs=[output_text, output_shape]
    )
    
    gr.Examples(
        examples=[
            ["NLYIQWLKDGGPSSGRPPPS"],  # Trp-cage
            ["MKTVRQERLKSIVRILERSKEPVSGAQLAEELSVSRQVIVQDIAYLRSLGYNIVATPRGYVLAGG"]  # Example from our tests
        ],
        inputs=input_seq
    )

# Launch the interface
if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)