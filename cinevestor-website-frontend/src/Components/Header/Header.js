import React, { useState } from 'react';
import './Header.css';
import HeaderLogo from '../../assets/Header/CinevestorLogo-removebg-preview.png';
import { Menu, X } from 'lucide-react';

const Header = () => {
  const [menuOpen, setMenuOpen] = useState(false);

  const toggleMenu = () => setMenuOpen(!menuOpen);
  const closeMenu = () => setMenuOpen(false);

  return (
    <header className="header">
      <div className="logo">
        <a href="/home">
          <img src={HeaderLogo} alt="Cinevestor Logo" className="logo-icon" />
        </a>
      </div>

      {/* Navigation Links */}
      <nav className={`nav-links ${menuOpen ? 'open' : ''}`}>
        {/* Close Button */}
        <div className="close-menu" onClick={closeMenu}>
          <X size={32} />
        </div>

        <a href="/home" className="nav-item" onClick={closeMenu}>Home</a>
        <a href="/about" className="nav-item" onClick={closeMenu}>About</a>
        <a href="/explore" className="nav-item" onClick={closeMenu}>Explore Projects</a>
        <a href="/updates" className="nav-item" onClick={closeMenu}>Updates</a>
        <a href="/contact" className="nav-item" onClick={closeMenu}>Contact</a>
        <a href="https://contributor.cinevestor.in" 
           className="button primary mobile-btn" target="_blank" rel="noopener noreferrer" onClick={closeMenu}>
          Register Now
        </a>
      </nav>

      {/* Desktop Button
      <a href="http://4.187.209.4/" 
         className="button primary desktop-btn" target="_blank" rel="noopener noreferrer">
        Active
      </a>

      {/* Desktop Button */}
      {/* <a href="https://docs.google.com/forms/d/e/1FAIpQLSft_NxzM8ffvb-0F_p4s-nPfYN__ue1MHq58t3C5rZ9AobKIw/viewform" 
         className="button primary desktop-btn" target="_blank" rel="noopener noreferrer">
        Join the Waitlist
      </a> */} 
            {/* Desktop Buttons */}
      <div className="desktop-buttons">
        <a href="https://contributor.cinevestor.in" 
           className="button primary desktop-btn" 
           target="_blank" 
           rel="noopener noreferrer">
          Register
        </a>
        {/* <a href="https://docs.google.com/forms/d/e/1FAIpQLSft_NxzM8ffvb-0F_p4s-nPfYN__ue1MHq58t3C5rZ9AobKIw/viewform" 
           className="button primary desktop-btn" 
           target="_blank" 
           rel="noopener noreferrer">
          Join the Waitlist
        </a> */}
      </div>


      {/* Hamburger Icon */}
      {!menuOpen && (
        <div className="menu-icon" onClick={toggleMenu}>
          <Menu size={28} />
        </div>
      )}
    </header>
  );
};

export default Header;


// import React, { useState } from 'react';
// import './Header.css';
// import HeaderLogo from '../../assets/Header/CinevestorLogo-removebg-preview.png';
// import { Menu, X } from 'lucide-react'; // lightweight icons

// const Header = () => {
//   const [menuOpen, setMenuOpen] = useState(false);

//   const toggleMenu = () => setMenuOpen(!menuOpen);

//   return (
//     <>
//       <header className="header">
//         <div className="logo">
//           {/* <img src={HeaderLogo} alt="Cinevestor Logo" className="logo-icon" /> */}
//           <a href="home"><img src={HeaderLogo} alt="Cinevestor Logo" className="logo-icon" /></a>
//         </div>

//         {/* Desktop Navigation */}
//         <nav className={`nav-links ${menuOpen ? 'open' : ''}`}>
//           <a href="/home" className="nav-item">Home</a>
//           <a href="/about" className="nav-item">About</a>
//           <a href="/explore" className="nav-item">Explore Projects</a>
//           <a href="/updates" className="nav-item">Updates</a>
//           <a href="/contact" className="nav-item">Contact</a>
//           <a href="#" className="button primary mobile-btn">Register Now</a>
//         </nav>

//         {/* Desktop Button */}
//         <a href="https://docs.google.com/forms/d/e/1FAIpQLSft_NxzM8ffvb-0F_p4s-nPfYN__ue1MHq58t3C5rZ9AobKIw/viewform" className="button primary desktop-btn" target="_blank" 
// rel="noopener noreferrer">Join the Waitlist</a>

//         {/* Hamburger Icon */}
//         <div className="menu-icon" onClick={toggleMenu}>
//           {menuOpen ? <X size={28} /> : <Menu size={28} />}
//         </div>
//       </header>
//     </>
//   );
// };

// export default Header;
