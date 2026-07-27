
import React, { useState, useEffect } from 'react';
import { Helmet } from "react-helmet-async"; // 1. SEO Library
import ReactGA from "react-ga4"; // 2. Analytics Library
import './Explore.css';
import "../Home/Home.css";
import Header from '../../Components/Header/Header';
import Footer from '../../Components/Footer/Footer';
import ProjectPlaceholder from '../../assets/Home/MoviePoster.jpg';
import { useNavigate } from "react-router-dom";


const createSlug = (text = "") =>
  text
    .toLowerCase()
    .trim()
    .replace(/[^a-z0-9\s-]/g, "")
    .replace(/\s+/g, "-");

const ProjectCard = ({ project }) => {
  const [expanded, setExpanded] = useState(false);
  const navigate = useNavigate();

  let posterPath = null;
  if (Array.isArray(project.posters) && project.posters.length > 0) {
    posterPath = project.posters[0];
  } else if (typeof project.posters === "string") {
    try {
      const parsed = JSON.parse(project.posters);
      if (Array.isArray(parsed) && parsed.length > 0) posterPath = parsed[0];
    } catch {}
  }

  const imageUrl = posterPath || ProjectPlaceholder;

  const fundingGoal = project.fundingGoal || 500000;
  const raised = project.AmountRaised || 0;
  const progress = Math.min((raised / fundingGoal) * 100, 100);
  const projectStage = project.stage || "N/A";
  const projectLink = `/project/${project.ProjectID}/${project.slug || createSlug(project.title)}`;

  const MAX_CHARS = 140;
const fullText = project.briefStory || "";
const isLong = fullText.length > MAX_CHARS

  return (
    <div
    className={`explore-project-card ${expanded ? "expanded" : ""}`}
    onClick={() => navigate(projectLink)}
    style={{ cursor: "pointer" }}
>

      
      {/* IMAGE */}
      <div className="card-image-wrapper">
        <img src={imageUrl} alt={project.title} loading="lazy" />
        <span className="stage-tag">{projectStage}</span>
      </div>

      {/* INFO */}
      <div className="card-body">
        <span className="project-card-genre">MOVIES</span>
        <h3 className="project-card-title">{project.title}</h3>

        {/* DESCRIPTION WITH READ MORE */}
        <p className="project-card-description">
  {!expanded ? (
    <>
      {isLong ? fullText.slice(0, MAX_CHARS) : fullText}
      {isLong && (
        <>
          {"... "}
          <span
            className="read-more"
            onClick={(e) => {
              e.stopPropagation();
              setExpanded(true);
            }}
          >
            Read more
          </span>
        </>
      )}
    </>
  ) : (
    <>
      {fullText}
      {" "}
      <span
        className="read-more"
        onClick={(e) => {
          e.stopPropagation();
          setExpanded(false);
        }}
      >
        Read less
      </span>
    </>
  )}
</p>
        


 

        {/* PROGRESS */}
        <div className="project-progress">
          <div className="progress-bar-container">
            <div
              className="progress-bar"
              style={{ width: `${progress}%` }}
            />
          </div>
          <div className="progress-metrics-line">
            <span>{Math.round(progress)}% Funded</span>
            <span>₹{fundingGoal.toLocaleString("en-IN")}</span>
          </div>
        </div>

        {/* METRICS */}
        <div className="key-metrics-grid">
          <div><strong>Min:</strong> ₹{project.minContribution || "N/A"}</div>
          <div><strong>Lang:</strong> {project.language || "N/A"}</div>
          <div><strong>Timeline:</strong> {project.timeline || "N/A"}</div>
          <div><strong>Profit:</strong> upto {project.profitPlan || "N/A"}%</div>
        </div>
      </div>

      {/* CTA */}
      <div className="card-footer">
      <a
        href={projectLink}
        className="btn-outline"
        onClick={(e) => e.stopPropagation()}
      >
        View Details
      </a>

      <a
        href="https://contributor.cinevestor.in"
        className="btn-primary"
        onClick={(e) => e.stopPropagation()}
      >
        Contribute
      </a>
    </div>

    </div>
  );
};



// --- MAIN EXPLORE COMPONENT ---
const Explore = () => {
    const [allProjects, setAllProjects] = useState([]);
    const [filteredProjects, setFilteredProjects] = useState([]);
    const [loading, setLoading] = useState(true);
    const [showHighlyFunded, setShowHighlyFunded] = useState(false); 
    const [activeFilter, setActiveFilter] = useState('All Projects');
    const [searchTerm, setSearchTerm] = useState('');

    // 1. Fetch Projects
    useEffect(() => {
        // GA: Track Page View
        ReactGA.send({ hitType: "pageview", page: "/explore", title: "Explore Projects" });

        fetch('/api/projects')
            .then(res => res.json())
            .then(data => {
                const approvedProjects = data.filter(project => project.status === "Approved");
                const projectsWithProgress = approvedProjects.map(project => ({
                    ...project,
                    currentFunding: project.AmountRaised || 0,
                    fundingGoal: project.fundingGoal || 500000
                }));
                setAllProjects(projectsWithProgress);
                setLoading(false);
            })
            .catch(err => { console.error("Error fetching projects:", err); setLoading(false); });
    }, []);

    // 2. Filter Logic
    useEffect(() => {
        let results = allProjects;
        if (showHighlyFunded) results = results.filter(project => (project.currentFunding / project.fundingGoal) * 100 >= 50);
        if (activeFilter !== 'All Projects') results = results.filter(project => project.stage === activeFilter || project.genreCategory === activeFilter);
        if (searchTerm) {
            const lower = searchTerm.toLowerCase();
            results = results.filter(project => project.title?.toLowerCase().includes(lower) || project.briefStory?.toLowerCase().includes(lower) || project.genreCategory?.toLowerCase().includes(lower) || project.language?.toLowerCase().includes(lower));
        }
        setFilteredProjects(results);
    }, [activeFilter, searchTerm, allProjects, showHighlyFunded]);

    const filters = ['All Projects', 'Development', 'Production', 'Pre-Production', 'Post-Production'];

    // 3. GENERATE SCHEMA FOR GOOGLE (CollectionPage)
    // This creates a list of all loaded movies for SEO
    const structuredData = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "Explore Film Projects | Cinevestor",
        "description": "Browse active film projects available for contribution.",
        "url": "https://cinevestor.com/explore",
        "mainEntity": {
            "@type": "ItemList",
            "itemListElement": allProjects.map((project, index) => ({
                "@type": "ListItem",
                "position": index + 1,
                "url": `https://cinevestor.com/project/${project.ProjectID}`,
                "name": project.title,
                "description": project.briefStory ? project.briefStory.substring(0, 100) : "Film Project"
            }))
        }
    };

    return (
        <>
            {/* 4. HELMET SEO TAGS */}
            <Helmet>
                <title>Explore Film Projects | Cinevestor</title>
                <meta name="description" content="Discover and sponsor independent Indian films. Browse projects by genre, stage, and funding goals. Join the Cinevestor community." />
                <meta name="keywords" content="browse films, fund movies, indian cinema projects, film contribution, cinevestor explore" />
                <link rel="canonical" href="https://cinevestor.com/explore" />
                <script type="application/ld+json">
                    {JSON.stringify(structuredData)}
                </script>
            </Helmet>

            <Header />
            <section className="explore-hero-section">
                <h1>Explore Film Projects</h1>
                <p>Discover our curated collection of film projects seeking financial contribution. Find the perfect project to support and be part of the cinematic journey.</p>
            </section>

            <section className="filter-section">
                <div className="search-bar">
                    <input 
                        type="text" 
                        placeholder="Search projects..." 
                        value={searchTerm} 
                        onChange={(e) => setSearchTerm(e.target.value)} 
                    />
                    <span className="search-icon">🔍</span>
                </div>
                <div className="filter-buttons-container">
                    <button 
                        className={`filter-button dedicated-filter ${showHighlyFunded ? 'active' : ''}`} 
                        onClick={() => {
                            setShowHighlyFunded(prev => !prev);
                            ReactGA.event({ category: "Filter", action: "Toggle_Highly_Funded" });
                        }}
                    >
                        {showHighlyFunded ? '✅ Showing 50%+ Funded' : 'Show Only 50%+ Funded'}
                    </button>
                    {filters.map(filter => (
                        <button 
                            key={filter} 
                            className={`filter-button ${activeFilter === filter ? 'active' : ''}`} 
                            onClick={() => {
                                setActiveFilter(filter);
                                // GA: Track which filter users click
                                ReactGA.event({ category: "Filter", action: "Click_Category", label: filter });
                            }}
                        >
                            {filter}
                        </button>
                    ))}
                </div>
            </section>

            <section className="projects-section">
                <h1>Current Projects ({filteredProjects.length})</h1>
                {loading ? (
                    <p className="loading-message">Loading cinematic projects...</p>
                ) : (
                    filteredProjects.length > 0 ? (
                        <div className="project-grid">
                            {filteredProjects.map(project => (
                                <ProjectCard key={project.ProjectID || project.title} project={project} />
                            ))}
                        </div>
                    ) : (
                        <p className="no-results-message">No projects match the current filter/search criteria.</p>
                    )
                )}
            </section>
            {/* WhatsApp Floating Button */}
            <a
              href="https://wa.me/919145594704?text=Hello%20Cinevestor,%20I%20want%20to%20know%20more%20about%20your%20film%20projects."
              className="whatsapp-float-btn"
              target="_blank"
              rel="noopener noreferrer"
            >
              <i className="fab fa-whatsapp"></i>
            </a>

            <Footer />
        </>
    );
};

export default Explore;