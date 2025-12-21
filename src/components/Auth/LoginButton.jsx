/**
 * LoginButton component that integrates with Docusaurus theme.
 * Shows login button that opens the login modal when clicked.
 */
import React, { useState } from 'react';
import LoginModal from './LoginModal';

const LoginButton = () => {
  const [isModalOpen, setIsModalOpen] = useState(false);

  const handleLoginSuccess = () => {
    // Handle successful login
    console.log('Login successful');
    // You can add additional logic here, like updating user context
  };

  return (
    <>
      <button
        onClick={() => setIsModalOpen(true)}
        className="bg-blue-600 hover:bg-blue-700 text-white font-medium py-2 px-4 rounded-md transition duration-200 ease-in-out transform hover:scale-105"
      >
        Login / Sign Up
      </button>

      <LoginModal
        isOpen={isModalOpen}
        onClose={() => setIsModalOpen(false)}
        onLoginSuccess={handleLoginSuccess}
      />
    </>
  );
};

export default LoginButton;