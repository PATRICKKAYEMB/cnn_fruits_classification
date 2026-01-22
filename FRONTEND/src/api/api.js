import  Axios  from "axios";

export const BASE_URL = "http://127.0.0.1:8000/api/"

export const api= Axios.create({
    baseURL:BASE_URL
})


export const PredictImage = async (file) => {
  const formData = new FormData();
  formData.append("image", file);

  // Utilisez async/await et retournez .data
  const response = await api.post("/predict/", formData, {
    headers: {
      "Content-Type": "multipart/form-data",
    },
  });
  return response.data; 
};


