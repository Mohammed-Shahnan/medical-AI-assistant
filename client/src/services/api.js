import axios from 'axios';


const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';


export const uploadPDFsAPI = async (files) => {
    const formData = new FormData();


    Array.from(files).forEach((file) => {
        formData.append('files', file);
    });

    const response = await axios.post(`${API_BASE_URL}/upload_pdfs`, formData);

    return response.data;
};


export const askQuestionAPI = async (question) => {
    const response = await axios.post(`${API_BASE_URL}/ask`, { question });


    return response.data;
}