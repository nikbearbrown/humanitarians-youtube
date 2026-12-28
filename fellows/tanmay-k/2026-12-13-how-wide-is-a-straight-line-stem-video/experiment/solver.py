"""Forced 3D incompressible Navier-Stokes, periodic cube (2*pi)^3, pseudo-spectral.

Our own code. Rotational form  du/dt = P[u x w] - nu k^2 u + f,  spherical 2/3 dealiasing
(|k| <= N/3), integrating-factor RK2 (Heun) for the viscous term, constant-power forcing
in the low-wavenumber band 1 <= |k| <= 2.5 (injection rate exactly P_in).

Conventions: u_hat = rfftn(u)/N^3, so  mean(u^2)/2 = 0.5 * sum(w |u_hat|^2),  where w counts
the modes dropped by the real transform (2 for 0 < kz < N/2, else 1).
"""
import numpy as np
import scipy.fft as sf

W = 3  # FFT worker threads (kept modest on purpose)


class Solver:
    def __init__(self, N, nu, P_in=1.0, seed=1, kf_lo=1.0, kf_hi=2.5):
        self.N, self.nu, self.P_in = N, nu, P_in
        k1 = np.fft.fftfreq(N, 1.0 / N)
        kz = np.fft.rfftfreq(N, 1.0 / N)
        KX, KY, KZ = np.meshgrid(k1, k1, kz, indexing="ij")
        self.K = np.stack([KX, KY, KZ])
        self.K2 = KX**2 + KY**2 + KZ**2
        self.K2i = np.where(self.K2 == 0, 1.0, 1.0 / np.where(self.K2 == 0, 1, self.K2))
        self.kmax = N / 3.0
        self.mask = (self.K2 <= self.kmax**2).astype(float)
        self.w = np.where((kz == 0) | (kz == N // 2), 1.0, 2.0)[None, None, :] * np.ones((N, N, 1))
        kmag = np.sqrt(self.K2)
        self.band = ((kmag >= kf_lo) & (kmag <= kf_hi)).astype(float)
        self.shell = np.rint(kmag).astype(int)
        self.nshell = int(self.shell.max()) + 1
        self.rng = np.random.default_rng(seed)
        self.uh = None
        self.t = 0.0

    # ---- transforms -------------------------------------------------
    def fwd(self, a):
        return sf.rfftn(a, axes=(-3, -2, -1), norm="forward", workers=W)

    def inv(self, a):
        return sf.irfftn(a, s=(self.N,) * 3, axes=(-3, -2, -1), norm="forward", workers=W)

    def project(self, a):
        return a - self.K * ((self.K * a).sum(0) * self.K2i)

    # ---- fields -----------------------------------------------------
    def init_random(self, E0=0.5, k0=3.0):
        noise = self.fwd(self.rng.standard_normal((3, self.N, self.N, self.N)))
        kmag = np.sqrt(self.K2)
        amp = kmag**2 * np.exp(-((kmag / k0) ** 2))
        uh = self.project(noise * amp) * self.mask
        uh[:, 0, 0, 0] = 0
        self.uh = uh * np.sqrt(E0 / self.energy(uh))
        self.t = 0.0

    def init_taylor_green(self):
        x = np.arange(self.N) * 2 * np.pi / self.N
        X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
        u = np.stack([np.sin(X) * np.cos(Y) * np.cos(Z), -np.cos(X) * np.sin(Y) * np.cos(Z), 0 * X])
        self.uh = self.fwd(u) * self.mask
        self.t = 0.0

    # ---- diagnostics ------------------------------------------------
    def energy(self, uh=None):
        uh = self.uh if uh is None else uh
        return 0.5 * float((self.w * (np.abs(uh) ** 2).sum(0)).sum())

    def dissipation(self, uh=None):
        uh = self.uh if uh is None else uh
        return self.nu * float((self.w * self.K2 * (np.abs(uh) ** 2).sum(0)).sum())

    def spectrum(self, uh=None):
        uh = self.uh if uh is None else uh
        e = 0.5 * self.w * (np.abs(uh) ** 2).sum(0)
        return np.bincount(self.shell.ravel(), weights=e.ravel(), minlength=self.nshell)

    def divergence_max(self):
        return float(np.abs((self.K * self.uh).sum(0)).max())

    # ---- right-hand side ---------------------------------------------
    def nonlinear(self, uh):
        u = self.inv(uh)
        om = self.inv(1j * np.cross(self.K, uh, axis=0))
        c = np.cross(u, om, axis=0)
        nh = self.project(self.fwd(c)) * self.mask
        umax = float(np.abs(u).max(axis=(1, 2, 3)).sum())
        return nh, umax

    def forcing(self, uh):
        ub = uh * self.band
        Eb = 0.5 * float((self.w * (np.abs(ub) ** 2).sum(0)).sum())
        if Eb == 0:
            return 0 * uh
        return ub * (self.P_in / (2.0 * Eb))

    def rhs(self, uh, forced=True):
        nh, umax = self.nonlinear(uh)
        if forced:
            nh = nh + self.forcing(uh)
        return nh, umax

    def step(self, dt, forced=True):
        """One IF-RK2 (Heun) step. Returns the sum over components of max|u| at the start."""
        E = np.exp(-self.nu * self.K2 * dt)
        n1, umax = self.rhs(self.uh, forced)
        u1 = E * (self.uh + dt * n1)
        n2, _ = self.rhs(u1, forced)
        self.uh = E * self.uh + 0.5 * dt * (E * n1 + n2)
        self.t += dt
        return umax

    def dt_cfl(self, umax, cfl=0.4):
        return cfl / (self.kmax * max(umax, 1e-8))
