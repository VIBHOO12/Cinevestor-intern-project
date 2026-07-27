import React, { useState, useRef } from 'react';
import emailjs from '@emailjs/browser'; // Import EmailJS
import './Contact.css';
import Header from '../../Components/Header/Header';
import Footer from '../../Components/Footer/Footer';

const Contact = () => {
  const form = useRef(); // 1. Create a reference to the form

  // State for form data (used for UI and clearing inputs)
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    phone: '',
    purpose: '',
    message: ''
  });

  // State for submission status
  const [isSubmitted, setIsSubmitted] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  // Handle Input Change
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData({
      ...formData,
      [name]: value
    });
  };

  // Handle Form Submission
  const handleSubmit = (e) => {
    e.preventDefault();
    setIsLoading(true);

    // --- REAL EMAIL SENDING LOGIC ---
    emailjs.sendForm(
      'service_7shw15b',    // Your Service ID
      'template_54zocnk',   // Your Template ID
      form.current,         // The form reference
      'Z5WoHuX5jwXeSEPcw'   // Your Public Key
    )
    .then((result) => {
        console.log('SUCCESS!', result.text);
        setIsLoading(false);
        setIsSubmitted(true); // Show Success Message
        
        // Clear the form fields
        setFormData({ name: '', email: '', phone: '', purpose: '', message: '' });
    }, (error) => {
        console.log('FAILED...', error.text);
        setIsLoading(false);
        alert("Message failed to send. Please check your internet connection.");
    });
  };

  return (
    <div className="contact-page">
      <Header />

      <main className="contact-main-content">
        {/* Hero Section */}
        <section className="contact-hero">
          <h1>Contact Us</h1>
          <p>Reach out to us for support, collaborations, or inquiries. We're here to connect you with the world of cinema.</p>
        </section>

        {/* Contact Section */}
        <section className="contact-details-container">
          {/* Left Side: Email & Social */}
          <div className="contact-info">
            <div className="contact-card">
              <div className="icon-container">
                <i className="fas fa-envelope"></i>
              </div>
              <a href="mailto:reach@cinevestor.in">reach@cinevestor.in</a>
            </div>

            <section className="social-media">
              <h3>Follow Us on Social Media</h3>
              <div className="contact-social-icons">
                <a href="https://www.instagram.com/cinevestor/" className="social-icon"><i className="fab fa-instagram"></i></a>
                <a href="https://www.linkedin.com/showcase/officialcinevestor/" className="social-icon"><i className="fab fa-linkedin-in"></i></a>
                <a href="https://www.facebook.com/cinevestor" className="social-icon"><i className="fab fa-facebook-f"></i></a>
                <a href="https://www.youtube.com/@Cinevestor" className="social-icon"><i className="fab fa-youtube"></i></a>
              </div>
            </section>
          </div>

          {/* Right Side: Contact Form */}
          <div className="contact-form-container">
            {isSubmitted ? (
              // SUCCESS MESSAGE POPUP / VIEW
              <div className="success-message">
                <div className="success-icon">
                  <i className="fas fa-check-circle"></i>
                </div>
                <h3>Thank You!</h3>
                <p>Your message has been sent successfully.</p>
                <p>We will get back to you shortly.</p>
                <button className="reset-btn" onClick={() => setIsSubmitted(false)}>Send Another Message</button>
              </div>
            ) : (
              // ACTUAL FORM
              // IMPORTANT: Added ref={form} here
              <form className="contact-form" ref={form} onSubmit={handleSubmit}>
                <h3>Send us a message</h3>
                
                {/* Name */}
                <input 
                  type="text" 
                  name="name" 
                  placeholder="Your Name" 
                  value={formData.name} 
                  onChange={handleChange} 
                  required 
                />

                {/* Email */}
                <input 
                  type="email" 
                  name="email" 
                  placeholder="Your Email" 
                  value={formData.email} 
                  onChange={handleChange} 
                  required 
                />

                {/* Mobile Number */}
                <input 
                  type="tel" 
                  name="phone" 
                  placeholder="Mobile No / Phone No" 
                  value={formData.phone} 
                  onChange={handleChange} 
                  pattern="[0-9]{10}"
                  title="Please enter a valid 10-digit phone number"
                  required 
                />

                {/* Purpose Dropdown */}
                <select 
                  name="purpose" 
                  value={formData.purpose} 
                  onChange={handleChange} 
                  required
                  className="form-select"
                >
                  <option value="" disabled>Select Purpose of Visit</option>
                  <option value="Contributor">Contributor</option>
                  <option value="Filmmaker">Filmmaker</option>
                  <option value="Talent">Talent</option>
                  <option value="Other">Other</option>
                </select>

                {/* Message */}
                <textarea 
                  name="message" 
                  placeholder="Your Message" 
                  rows="5" 
                  value={formData.message} 
                  onChange={handleChange} 
                  required
                ></textarea>

                <button type="submit" disabled={isLoading}>
                  {isLoading ? 'Sending...' : 'Send Message'}
                </button>
              </form>
            )}
          </div>
        </section>
      </main>

      <Footer />
    </div>
  );
};

export default Contact;