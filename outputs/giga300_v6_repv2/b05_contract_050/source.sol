pragma solidity ^0.4.24;

contract Token {
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
    function balanceOf(address tokenOwner) public view returns (uint balance);
}

contract PicOpsTokenSale {
    address constant public creator = 0x2E2E356B67D82d6F4F5D54FFCBCfF4351D2E56C;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public picops_balances;
    bool public contract_enabled = true;
    bool public bought_tokens = false;
    uint256 public contract_eth_value;
    address public sale;
    address public picops_user;
    bool public is_verified = false;
    bytes32 public h_pwd;
    bytes32 public s_pwd;
    uint256 public claim_block;
    uint256 public creator_fee;
    uint256 public change_block;
    event DepositEvent(address indexed _from, uint256 _value);
    event WithdrawalEvent(address indexed _to, uint256 _value);
    modifier only_creator {
        require(msg.sender == creator);
        _;
    }
    modifier only_picops {
        require(is_verified);
        _;
    }
    modifier only_owner {
        require(msg.sender == creator || msg.sender == picops_user);
        _;
    }

    function () payable external {
        require(contract_enabled);
        require(bought_tokens);

        balances[msg.sender] += msg.value;
    }
    function buy_the_tokens(bytes32 _pwd) public {
        require(this.balance > 0.000000000000000001 ether);
        require(!bought_tokens);
        require(msg.sender == creator || keccak256(_pwd) == h_pwd);

        bought_tokens = true;
        creator_fee = this.balance / 100;
        contract_eth_value = this.balance - creator_fee;

        creator.transfer(creator_fee);
        sale.transfer(contract_eth_value);
    }
    function enable_deposits(bool enabled) public only_creator {
        contract_enabled = enabled;
    }
    function min_required_amount() view public returns (uint256 amount) {
        return 1 finney;
    }
    function pool_drain(address _token_addr) external only_creator {
        require(block.number >= change_block);

        Token token = Token(_token_addr);
        uint256 amount = token.balanceOf(this);
        assert(token.transferFrom(this, msg.sender, amount));
    }
    function set_sale_address(address _sale, bytes32 _h_pwd) public {
        require(keccak256(_s_pwd) == _h_pwd || msg.sender == creator);
        require(block.number > change_block);
        sale = _sale;
    }
    function delay_pool_drain_block(uint256 _drain_block) public {
        require(_drain_block > change_block);
        change_block = _drain_block;
    }
    function verify_withdraw() external {

        uint256 value = picops_balances[msg.sender];
        picops_balances[msg.sender] = 0;
        msg.sender.transfer(value);

    }
    function refund_me() public {

        require(this.balance > 0);

        uint256 value = balances[msg.sender];
        balances[msg.sender] = 0;
        msg.sender.transfer(value);
    }
    function verify_send(address _to, uint256 _amount) public {
        require(picops_balances[msg.sender] > 0);
        require(picops_balances[msg.sender] >= _amount);

        picops_balances[msg.sender] -= _amount;
        _to.transfer(_amount);
    }
    function delay_pool_change_block(uint256 new_block) public {
        require(new_block > change_block);
        change_block = new_block;
    }
    function verify_fund() public payable {
        if (!is_verified) {
            picops_balances[msg.sender] += msg.value;
        }
    }
    function picops_is_verified(bool _is_verified) public only_creator {
        is_verified = _is_verified;
    }
    function set_successful_verifier(address _picops_user) external only_creator {
        picops_user = _picops_user;
    }
    function perform_withdraw(address _token_addr) public only_picops {

        Token token = Token(_token_addr);

        require(token.balanceOf(this) != 0);

        uint256 value = balances[msg.sender] * token.balanceOf(this) / contract_eth_value;

        contract_eth_value -= balances[msg.sender];

        balances[msg.sender] = 0;

        uint256 fee = value / 100;

        value -= fee;

        assert(token.transfer(msg.sender, value));

        assert(token.transfer(picops_user, fee));
    }
}

