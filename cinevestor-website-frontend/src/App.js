import React, { useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import ScrollToTop from "./Components/ScrollToTop";
import './App.css';

import Home from './Pages/Home/Home';
import About from './Pages/About/About';
import Explore from './Pages/Explore/Explore';
import Updates from './Pages/Updates/Updates';
import Contact from './Pages/Contact/Contact';
import SocialShare from './Pages/SocialShare/SocialShare';
import Terms from './Pages/TermPage/Terms';
import PrivacyPolicy from './Pages/privacyPage/PrivacyPolicy';
import Disclaimer from './Pages/DisclamerPage/Disclaimer';
import RefundPolicy from './Pages/RefundPolicyPage/RefundPolicy';
import CinevestorTiers from './Pages/ContributionOption/CinevestorTiers';
import FaqPage from './Pages/Faq/FaqPage';

import BlogDetailPage from './Pages/DetailBlogPage/BlogDetailPage';
import ProjectPage from './Pages/DetailPage/ProjectPage';

import ReactGA from "react-ga4";

function App() {

  useEffect(() => {
    ReactGA.initialize("G-8NTG2HV6LP");
    ReactGA.send({ hitType: "pageview", page: window.location.pathname });
  }, []);

  return (
    <Router>
      <ScrollToTop />
      <div className="App">
        <Routes>

          {/* Redirect / → /home */}
          <Route path="/" element={<Navigate to="/home" />} />

          {/* Core SPA Pages */}
          <Route path="/home" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/explore" element={<Explore />} />
          <Route path="/updates" element={<Updates />} />
          <Route path="/contact" element={<Contact />} />
          <Route path="/social" element={<SocialShare />} />

          {/* ✅ BLOG & PROJECT — KEEP THESE */}
          <Route path="/blog/:slug" element={<BlogDetailPage />} />
          <Route path="/project/:id/:title" element={<ProjectPage />} />
          <Route path="/project/:id" element={<ProjectPage />} />

          {/* Legal / Info */}
          <Route path="/term" element={<Terms />} />
          <Route path="/privacy" element={<PrivacyPolicy />} />
          <Route path="/disclaimer" element={<Disclaimer />} />
          <Route path="/refund-policy" element={<RefundPolicy />} />
          <Route path="/contribution-option" element={<CinevestorTiers />} />
          <Route path="/faq" element={<FaqPage />} />

        </Routes>
      </div>
    </Router>
  );
}

export default App;
