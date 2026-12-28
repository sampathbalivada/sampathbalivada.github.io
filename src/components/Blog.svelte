<script>
    let posts = [];
    let isLoading = true;
    let hasError = false;

    async function fetchBlogPosts() {
        try {
            const response = await fetch("./posts.json");

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();

            if (!Array.isArray(data)) {
                throw new Error("Unexpected posts.json format.");
            }

            posts = data.filter((post) => post && post.title && post.url);
        } catch (error) {
            console.error("Error loading blog posts:", error);
            hasError = true;
            posts = [];
        } finally {
            isLoading = false;
        }
    }

    fetchBlogPosts();
</script>

<div>
    <h6 class="subtitle">latest blog posts:</h6>
    {#if isLoading}
        {#each [1, 2, 3] as _}
            <h6>
                <span class="blog-post">loading...</span>
            </h6>
        {/each}
    {:else if hasError || posts.length === 0}
        <h6>
            <span class="blog-post">unable to load recent posts</span>
        </h6>
    {:else}
        {#each posts.slice(0, 3) as post, i}
            <h6>
                <a
                    href={post.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    class="blog-post {i == 0 ? 'first' : ''}"
                    >> {post.title.toLowerCase()}</a
                >
            </h6>
        {/each}
    {/if}

    <h6>
        <a href="https://blog.sampath.dev" target="_blank" rel="noopener noreferrer" class="blog-link">
            view all blog posts
        </a>
    </h6>
</div>

<style>
    div {
        padding-left: 24px;
        border-left: 0.75px solid black;
    }

    a[target="_blank"]::after {
        content: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAoAAAAKCAYAAACNMs+9AAAAQElEQVR42qXKwQkAIAxDUUdxtO6/RBQkQZvSi8I/pL4BoGw/XPkh4XigPmsUgh0626AjRsgxHTkUThsG2T/sIlzdTsp52kSS1wAAAABJRU5ErkJggg==);
        margin: 0px 3px 0px 5px;
    }

    a {
        color: black;
        text-decoration: none;
    }

    a:hover {
        color: blue;
        text-decoration: underline;
    }

    .subtitle {
        font-weight: 300;
    }

    .blog-post {
        font-weight: 300;
    }

    .first {
        font-weight: 400;
    }

    .blog-link {
        font-weight: 400;
    }

    @media (prefers-color-scheme: dark) {
        a {
            color: white;
        }

        div {
            border-color: white;
        }

        a:hover {
            color: white;
        }

        a[target="_blank"]::after {
            content: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAoAAAAKCAYAAACNMs+9AAAAAXNSR0IArs4c6QAAAGFJREFUKFOlkMsRgEAIQ/M6sTS3Mu1MO4kuMzq4n5PcgDchAU3KtvOKbgA8gO1V0lb7AEnLAVQqPASTUgH2EGsVW+i58AFtL5IOSaHUhckeKwycyWtkmIb5B86e/ga533cB/51T+zztGjQAAAAASUVORK5CYII=);
            margin: 0px 3px 0px 5px;
        }
    }
</style>
