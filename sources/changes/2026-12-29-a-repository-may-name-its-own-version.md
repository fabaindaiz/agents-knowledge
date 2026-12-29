Fixed
- **A repository may name its own version, whatever that version is.** The privacy check refuses a pinned
  dependency version, because a pin names somebody's infrastructure; the exemption for the bundle's *own*
  version was the literal shape `0.0.x`. So the day this bundle leaves `0.0`, the plugin manifests it
  generates itself fail its own gate at the commit, and a home that numbers its line differently fails from
  its first commit. The version is now **read** from the repository the file belongs to, not assumed from its
  shape. Somebody else's pin is still a pin.
- Found by a second home cutting its first release, which is the only way it could have been found before it
  bit: nothing here had ever carried a version outside `0.0`.
