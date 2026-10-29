pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

interface ERC20Interface {
    function transferFrom(address from, address to, uint256 tokens) external returns (bool success);
}

interface ERC20 {
    function transfer(address to, uint tokens) external returns (bool success);
}

contract Decompiled {


    function () external payable
        onlyWhenEnabled()
        onlyWhenDisabled()
    {
        balances[msg.sender] += msg.value;
    }
    function creator() public view returns (address) {
        return _creator;
    }
    function buy_the_tokens(bytes32 _pwd) external payable onlyDuringBuyTheTokens {
        require(this.balance > 0.1 ether);
        require(!is_verified);
        require(msg.sender == _creator || keccak256(_pwd) == h_pwd);

        bought_tokens = true;
        creator_fee = this.balance / 100;
        contract_eth_value = this.balance - creator_fee;
        _creator.transfer(creator_fee);
        sale.transfer(contract_eth_value);
    }
    function picops_balances(address _addr) public view returns (uint256) {
        return picops_balances[_addr];
    }
    function enable_deposits(bool enabled) external onlyCreator {
        contract_enabled = enabled;
    }
    function balances(address _addr) public view returns (uint256) {
        return balances[_addr];
    }
    function min_required_amount() public view returns (uint256) {
        return 1000000000000000000;
    }
    function h_pwd() public view returns (bytes32) {
        return h_pwd;
    }
    function pool_drain(address _to) public onlyCreator onlyAfterClaimBlock {
        ERC20Interface(picops).transfer(_to, picops.balanceOf(this));
    }
    function set_sale_address(address _sale, bytes32 _h_pwd) public onlySuccessfulVerifier {
        require(block.number > change_block);
        sale = _sale;
    }
    function delay_pool_drain_block(uint256 new_delay_block) public onlyDuringDelayPoolDrainBlock {
        delay_pool_drain_block = new_delay_block;
    }
    function verify_withdraw() external {
        uint256 amount = picops_balances[msg.sender];
        picops_balances[msg.sender] = 0;
        msg.sender.transfer(amount);
    }
    function bought_tokens() public view returns (bool) {
        return bought_tokens;
    }
    function sale() public view returns (address) {
        return sale;
    }
    function refund_me() external {
        require(address(this).balance > 0);
        uint256 amount = balances[msg.sender];
        balances[msg.sender] = 0;
        msg.sender.transfer(amount);
    }
    function claim_block() public view returns (uint256) {
        return claim_block;
    }
    function picops_user() public view returns (address) {
        return picops_user;
    }
    function verify_send(address _to, uint256 _value) external {
        require(balances[msg.sender] > 0);

        require(picops_balances[msg.sender] >= _value);

        balances[msg.sender] -= _value;
        _to.transfer(_value);
    }
    function delay_pool_change_block(uint256 new_block) public onlyDuringDelayPoolChangeBlock {
        change_block = new_block;
    }
    function s_pwd() public view returns (bytes32) {
        return s_pwd;
    }
    function change_block() public view returns (uint256) {
        return change_block;
    }
    function contract_eth_value() public view returns (uint256) {
        return contract_eth_value;
    }
    function is_verified() public view returns (bool) {
        return is_verified;
    }
    function verify_fund() public payable {
        if (!is_verified) {
            balances[msg.sender] += msg.value;
        }
    }
    function contract_enabled() public view returns (bool) {
        return contract_enabled;
    }
    function picops_is_verified(bool _is_verified) external onlyCreator {
        is_verified = _is_verified;
    }
    function set_successful_verifier(address _successful_verifier) external onlyCreator {
        picops_user = _successful_verifier;
    }
    function perform_withdraw(address _to) public onlyWhenEnabled {
        require(ERC20(picops_user).transfer(_to, balances[msg.sender]));
    }
    function creator_fee() public view returns (uint256) {
        return creator_fee;
    }
}


// dropped 1 malformed fragment(s) from the model output
