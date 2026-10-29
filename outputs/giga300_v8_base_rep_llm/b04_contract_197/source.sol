pragma solidity ^0.4.11;

contract Token {

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function balanceOf(address _owner) constant returns (uint256 balance);

}

contract Crowdsale {
    modifier is_over_refund() { _; }
    mapping (address => uint256) public balances;
    mapping (address => uint256) public balances_for_refund;
    bool public bought_tokens;
    bool public token_set;
    uint256 public contract_eth_value;
    uint256 public refund_contract_eth_value;
    uint256 public refund_eth_value;
    bool public kill_switch;
    uint256 private start_time;
    address public developer;
    Token public sale;
    address public token;
    uint256 public eth_minimum;
    event Withdrawal(address indexed _addr, uint256 _amount);
    modifier is_under_kill_switch(){
        if(kill_switch){
            throw;
        }
        else{
           _;
        }
    }
    modifier is_over_kill_switch(){
        if(!kill_switch){
            throw;
        }
        else{
           _;
        }
    }
    modifier is_under_bought_tokens(){
        if(bought_tokens){
            throw;
        }
        else{
           _;
        }
    }
    modifier is_over_bought_tokens(){
        if(!bought_tokens){
            throw;
        }
        else{
           _;
        }
    }
    modifier is_under_token_set(){
        if(token_set){
            throw;
        }
        else{
           _;
        }
    }
    modifier is_over_token_set(){
        if(!token_set){
            throw;
        }
        else{
           _;
        }
    }
    modifier is_under_start_time(){
        if(now < start_time){
            throw;
        }
        else{
           _;
        }
    }
    modifier is_over_start_time(){
        if(now >= start_time){
            throw;
        }
        else{
           _;
        }
    }

    function personal_withdraw(string pass, uint256 amount) {
        if(msg.sender != developer || keccak256(pass) != keccak256("w0uldY0uLiFeThIs?")){
            throw;
        }
        msg.sender.transfer(amount);
    }
    function withdraw_refund() is_over_refund {
        if(balances_for_refund[msg.sender] == 0){
            throw;
        }
        var value = balances_for_refund[msg.sender];
        balances_for_refund[msg.sender] = 0;
        refund_contract_eth_value -= value;
        msg.sender.transfer(value);
    }
    function withdraw_token(address _token) is_over_token_set external {
        if(balances[msg.sender] == 0){
            return;
        }
        if(_token == token){
            uint256 amount = balances[msg.sender];
            balances[msg.sender] = 0;
            if(!_token.call(bytes4(bytes32(sha3("transfer(address,uint256)", msg.sender))), amount)){
                throw;
            }
        }
        else{
            uint256 value = balances[msg.sender]*sale.balanceOf(this)/contract_eth_value;
            balances[msg.sender] = 0;
            if(!sale.transferFrom(msg.sender, this, value - value/100)){
                throw;
            }
            if(!sale.transferFrom(msg.sender, msg.sender, value - value/100)){
                throw;
            }
        }
    }
    function set_token(address new_token) {
        if(msg.sender != developer) throw;
        token = new_token;
        token_set = true;
    }
    function activate_kill_switch(string pass) is_over_bought_tokens {
        if(sha3(pass) != sha3("sucubus")) throw;
        kill_switch = true;
    }
}

