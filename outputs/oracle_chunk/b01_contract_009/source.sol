pragma solidity 0.4.25;

contract IAccessPolicy {

    function allowed(
        address subject,
        bytes32 role,
        address object,
        bytes4 verb
    )
        public
        returns (bool);
}

contract IERC223Callback {

    function tokenFallback(address from, uint256 amount, bytes data)
        public;

}

contract IERC677Callback {

    function receiveApproval(
        address from,
        uint256 amount,
        address token,
        bytes data
    )
        public
        returns (bool success);

}

contract EtherToken {
    mapping(address => uint256) internal _balances;
    uint256 internal _totalSupply;
    mapping (address => mapping (address => uint256)) private _allowed;
    string private NAME;
    string private SYMBOL;
    uint8 private DECIMALS;
    string private VERSION;
    bytes32 internal constant ROLE_ACCESS_CONTROLLER = 0xac42f8beb17975ed062dcb80c63e6d203ef1c2c335ced149dc5664cc671cb7da;
    IAccessPolicy private _accessPolicy;
    bytes32 internal constant ROLE_NEUMARK_ISSUER = 0x921c3afa1f1fff707a785f953a1e197bd28c9c50e300424e015953cbf120c06c;
    bytes32 internal constant ROLE_NEUMARK_BURNER = 0x19ce331285f41739cd3362a3ec176edffe014311c0f8075834fdd19d6718e69f;
    bytes32 internal constant ROLE_SNAPSHOT_CREATOR = 0x08c1785afc57f933523bc52583a72ce9e19b2241354e04dd86f41f887e3d8174;
    bytes32 internal constant ROLE_TRANSFER_ADMIN = 0xb6527e944caca3d151b1f94e49ac5e223142694860743e66164720e034ec9b19;
    bytes32 internal constant ROLE_RECLAIMER = 0x0542bbd0c672578966dcc525b30aa16723bb042675554ac5b0362f86b6e97dc5;
    bytes32 internal constant ROLE_PLATFORM_OPERATOR_REPRESENTATIVE = 0xb2b321377653f655206f71514ff9f150d0822d062a5abcf220d549e1da7999f0;
    bytes32 internal constant ROLE_EURT_DEPOSIT_MANAGER = 0x7c8ecdcba80ce87848d16ad77ef57cc196c208fc95c5638e4a48c681a34d4fe7;
    bytes32 internal constant ROLE_IDENTITY_MANAGER = 0x32964e6bc50f2aaab2094a1d311be8bda920fc4fb32b2fb054917bdb153a9e9e;
    bytes32 internal constant ROLE_EURT_LEGAL_MANAGER = 0x4eb6b5806954a48eb5659c9e3982d5e75bfb2913f55199877d877f157bcc5a9b;
    bytes32 internal constant ROLE_UNIVERSE_MANAGER = 0xe8d8f8f9ea4b19a5a4368dbdace17ad71a69aadeb6250e54c7b4c7b446301738;
    bytes32 internal constant ROLE_GAS_EXCHANGE = 0x9fe43636e0675246c99e96d7abf9f858f518b9442c35166d87f0934abef8a969;
    bytes32 internal constant ROLE_TOKEN_RATE_ORACLE = 0xa80c3a0c8a5324136e4c806a778583a2a980f378bdd382921b8d28dcfe965585;
    IBasicToken constant internal RECLAIM_ETHER = IBasicToken(0x0);
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 amount
    );
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 amount
    );
    event LogAccessPolicyChanged(
        address controller,
        IAccessPolicy oldPolicy,
        IAccessPolicy newPolicy
    );
    event LogDeposit(
        address indexed to,
        uint256 amount
    );
    event LogWithdrawal(
        address indexed from,
        uint256 amount
    );
    event LogWithdrawAndSend(
        address indexed from,
        address indexed to,
        uint256 amount
    );
    modifier only(bytes32 role) {
        require(_accessPolicy.allowed(msg.sender, role, this, msg.sig));
        _;
    }

    function name()
    public
    constant
    returns (string);
    function approve(address spender, uint256 amount)
    public
    returns (bool success);
    function totalSupply()
    public
    constant
    returns (uint256);
    function transferFrom(address from, address to, uint256 amount)
    public
    returns (bool success);
    function withdraw(uint256 amount)
        public
    {
        withdrawPrivate(amount);
        msg.sender.transfer(amount);
    }
    function withdrawPrivate(uint256 amount)
        private
    {
        require(_balances[msg.sender] >= amount);
        _balances[msg.sender] = sub(_balances[msg.sender], amount);
        _totalSupply = sub(_totalSupply, amount);
        emit LogWithdrawal(msg.sender, amount);
        emit Transfer(msg.sender, address(0), amount);
    }
    function sub(uint256 a, uint256 b)
        internal
        pure
        returns (uint256)
    {
        assert(b <= a);
        return a - b;
    }
    function decimals()
    public
    constant
    returns (uint8);
    function version()
        public
        constant
        returns (string)
    {
        return VERSION;
    }
    function setAccessPolicy(IAccessPolicy newPolicy, address newAccessController)
        public
        only(ROLE_ACCESS_CONTROLLER)
    {

        require(newPolicy.allowed(newAccessController, ROLE_ACCESS_CONTROLLER, this, msg.sig));

        IAccessPolicy oldPolicy = _accessPolicy;
        _accessPolicy = newPolicy;

        emit LogAccessPolicyChanged(msg.sender, oldPolicy, newPolicy);
    }
    function withdrawAndSend(address sendTo, uint256 amount)
        public
        payable
    {

        require(amount >= msg.value, "NF_ET_NO_DEPOSIT");
        if (amount > msg.value) {
            uint256 withdrawRemainder = amount - msg.value;
            withdrawPrivate(withdrawRemainder);
        }
        emit LogWithdrawAndSend(msg.sender, sendTo, amount);
        sendTo.transfer(amount);
    }
    function balanceOf(address owner)
    public
    constant
    returns (uint256 balance);
    function contractId() public pure returns (bytes32 id, uint256 version) {
        return (0x75b86bc24f77738576716a36431588ae768d80d077231d1661c2bea674c6373a, 0);
    }
    function depositAndTransfer(address transferTo, uint256 amount, bytes data)
        public
        payable
    {
        depositPrivate();
        transfer(transferTo, amount, data);
    }
    function depositPrivate()
        private
    {
        _balances[msg.sender] = add(_balances[msg.sender], msg.value);
        _totalSupply = add(_totalSupply, msg.value);
        emit LogDeposit(msg.sender, msg.value);
    }
    function add(uint256 a, uint256 b)
        internal
        pure
        returns (uint256)
    {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function symbol()
    public
    constant
    returns (string);
    function transfer(address to, uint256 amount)
    public
    returns (bool success);
    function transfer(address to, uint256 amount, bytes data)
        public
        returns (bool)
    {
        BasicToken.mTransfer(msg.sender, to, amount);

        if (isContract(to)) {

            IERC223Callback(to).tokenFallback(msg.sender, amount, data);
        }
        return true;
    }
    function mTransfer(
        address from,
        address to,
        uint256 amount
    )
        internal;
    function isContract(address addr)
        internal
        constant
        returns (bool)
    {
        uint256 size;

        assembly { size := extcodesize(addr) }
        return size > 0;
    }
    function approveAndCall(
        address spender,
        uint256 amount,
        bytes extraData
    )
        public
        returns (bool success)
    {
        require(approve(spender, amount));

        success = IERC677Callback(spender).receiveApproval(
            msg.sender,
            amount,
            this,
            extraData
        );
        require(success);

        return true;
    }
    function deposit()
        public
        payable
    {
        depositPrivate();
        emit Transfer(address(0), msg.sender, msg.value);
    }
    function allowance(address owner, address spender)
    public
    constant
    returns (uint256 remaining);
    function accessPolicy()
        public
        constant
        returns (IAccessPolicy)
    {
        return _accessPolicy;
    }
    function reclaim(IBasicToken token)
        public
    {

        require(token != RECLAIM_ETHER);
        Reclaimable.reclaim(token);
    }
}
