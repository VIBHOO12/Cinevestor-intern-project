import React from 'react';
import './SocialShare.css'; // Iske liye CSS file banana hoga

const SocialShare = ({ projectTitle, url }) => {
    // URL Encoding for special characters
    const encodedUrl = encodeURIComponent(url);
    const encodedTitle = encodeURIComponent(`Check out this exciting film project: ${projectTitle}`);

    const shareLinks = [
        {
            name: "WhatsApp",
            icon: "fab fa-whatsapp",
            color: "#25D366",
            link: `https://api.whatsapp.com/send?text=${encodedTitle} - ${encodedUrl}`
        },
        {
            name: "Twitter/X",
            icon: "fab fa-twitter",
            color: "#1DA1F2",
            link: `https://twitter.com/intent/tweet?url=${encodedUrl}&text=${encodedTitle}`
        },
        {
            name: "Facebook",
            icon: "fab fa-facebook-f",
            color: "#1877F2",
            link: `https://www.facebook.com/sharer/sharer.php?u=${encodedUrl}`
        },
        {
            name: "LinkedIn",
            icon: "fab fa-linkedin-in",
            color: "#0A66C2",
            link: `https://www.linkedin.com/shareArticle?mini=true&url=${encodedUrl}&title=${encodedTitle}`
        }
    ];

    return (
        <div className="social-share-container">
            <h4>Share This Project</h4>
            <div className="share-icons">
                {shareLinks.map((share) => (
                    <a
                        key={share.name}
                        href={share.link}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="share-icon-link"
                        style={{ backgroundColor: share.color }}
                        title={`Share on ${share.name}`}
                    >
                        <i className={share.icon}></i>
                    </a>
                ))}
            </div>
        </div>
    );
};

export default SocialShare;