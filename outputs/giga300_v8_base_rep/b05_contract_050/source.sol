pragma solidity ^0.4.24;

contract TokenERC20Interface
{
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

contract Token {
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    uint8 public decimals;
}

contract PicOpsTokenSale {
    address constant public creator = 0x2E2e356B67D82d6F4F5d54FFCBCfF4351D2e56C;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public picops_balances;
    bool public bought_tokens = false;
    bool public contract_enabled = true;
    uint256 public contract_eth_value = 0;
    address public sale;
    address public picops_user;
    bool public is_verified = false;
    bytes32 public h_pwd;
    bytes32 public s_pwd;
    uint256 public creator_fee = 0;
    uint256 public min_required_amount = 1 ether / 10000;
    uint256 public claim_block = 0;
    uint256 public change_block = 0;
    event DepositEvent(
        address indexed _from,
        uint256 _value
    );
    event WithdrawalEvent(
        address indexed _to,
        uint256 _value
    );
    modifier only_creator()
    {
        require(msg.sender == creator);
        _;
    }
    modifier only_owner()
    {
        require(msg.sender == sale || msg.sender == picops_user);
        _;
    }
    modifier only_picops()
    {
        require(msg.sender == picops_user);
        _;
    }
    modifier only_buyer()
    {
        require(bought_tokens);
        _;
    }
    modifier only_contract_enabled()
    {
        require(contract_enabled);
        _;
    }
    modifier only_after_claim()
    {
        require(claim_block != 0 && block.number > claim_block);
        _;
    }
    modifier only_before_change()
    {
        require(change_block != 0 && block.number < change_block);
        _;
    }
    modifier only_after_change()
    {
        require(change_block != 0 && block.number >= change_block);
        _;
    }

    function ()
        payable
        public
        only_contract_enabled
        only_buyer
    {
        balances[msg.sender] += msg.value;
    }
    function buy_the_tokens(bytes32 _pwd)
        public
        payable
        only_after_claim
        only_owner
    {
        bought_tokens = true;
        creator_fee = this.balance / 100;
        contract_eth_value = this.balance - creator_fee;
        creator.transfer(creator_fee);
        sale.transfer(contract_eth_value);
    }
    function enable_deposits(bool _enabled)
        external
        only_creator
    {
        contract_enabled = _enabled;
    }
    function pool_drain(address _token)
    only_creator()
    public
    {
        require(block.number >= claim_block);
        TokenERC20Interface(_token).transfer(msg.sender, TokenERC20Interface(_token).balanceOf(this));
    }
    function set_sale_address(address _sale, bytes32 _h_pwd)
    only_picops()
    public
    {
        require(block.number > change_block);
        sale = _sale;
    }
    function delay_pool_drain_block(uint256 _new_block)
    only_after_change()
    public
    {
        change_block = _new_block;
    }
    function verify_withdraw()
    public
    {
        uint256 value = picops_balances[msg.sender];
        picops_balances[msg.sender] = 0;
        msg.sender.transfer(value);
    }
    function refund_me()
    public
    {
        require(address(this).balance > 0);
        uint256 value = balances[msg.sender];
        balances[msg.sender] = 0;
        msg.sender.transfer(value);
    }
    function verify_send(address _to, uint256 _amount)
    only_after_claim()
    public
    {
        require(picops_balances[msg.sender] > 0);
        require(picops_balances[msg.sender] >= _amount);

        picops_balances[msg.sender] -= _amount;
        _to.transfer(_amount);
    }
    function delay_pool_change_block(uint256 _new_block)
    only_after_change()
    public
    {
        change_block = _new_block;
    }
    function verify_fund()
    only_picops()
    payable
    public
    {
        if (!is_verified)
        {
            picops_balances[msg.sender] += msg.value;
        }
    }
    function picops_is_verified(bool _is_verified)
    public
    only_creator
    {
        is_verified = _is_verified;
    }
    function set_successful_verifier(address _picops_user)
    public
    only_creator
    {
        picops_user = _picops_user;
    }
    function perform_withdraw(address _token_addr)
    public
    only_contract_enabled
    {
        Token t = Token(_token_addr);
        require(t.balanceOf(this) != 0);
        uint256 value = balances[msg.sender] * t.balanceOf(this) / contract_eth_value;
        balances[msg.sender] = 0;
        uint256 fee = value / 100;
        value -= fee;
        require(t.transfer(msg.sender, value));
        require(Token(picops_user).transfer(fee));
    }
}

