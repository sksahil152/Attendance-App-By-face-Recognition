import numpy as np
from deepface import DeepFace
from sklearn.metrics.pairwise import cosine_similarity
import cv2

class FaceEngine:
    
    def extract_embedding(self, image):
        """Return embedding list from image path or numpy array."""
        
        rep = DeepFace.represent(
            img_path=image,
            model_name="Facenet",
            enforce_detection=False
        )
        embedding = np.array(rep[0]["embedding"], dtype=float)
        return embedding.tolist()

    def similarity(self, emb1, emb2):
        """Cosine similarity."""
        emb1 = np.array(emb1)
        emb2 = np.array(emb2)
        return float(cosine_similarity([emb1], [emb2])[0][0])

engine = FaceEngine()
