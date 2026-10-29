pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract MyToken {
    using SafeMath for uint256;
    address public owner;
    address public admin;
    address public tokenReward1;
    address public tokenReward2;
    address public tokenReward3;
    address public tokenReward4;
    address public tokenReward5;
    address public tokenReward6;
    address public tokenReward7;
    address public tokenReward8;
    address public tokenReward9;
    address public tokenReward10;
    address public tokenReward11;
    address public tokenReward12;
    address public tokenReward13;
    address public tokenReward14;
    address public tokenReward15;
    address public tokenReward16;
    address public tokenReward17;
    address public tokenReward18;
    address public tokenReward19;
    address public tokenReward20;
    address public tokenReward21;
    address public tokenReward22;
    address public tokenReward23;
    address public tokenReward24;
    address public tokenReward25;
    address public tokenReward26;
    address public tokenReward27;
    address public tokenReward28;
    address public tokenReward29;
    address public tokenReward30;
    address public tokenReward31;
    address public tokenReward32;
    address public tokenReward33;
    address public tokenReward34;
    address public tokenReward35;
    address public tokenReward36;
    address public tokenReward37;
    address public tokenReward38;
    address public tokenReward39;
    address public tokenReward40;
    address public tokenReward41;
    address public tokenReward42;
    address public tokenReward43;
    address public tokenReward44;
    address public tokenReward45;
    address public tokenReward46;
    address public tokenReward47;
    address public tokenReward48;
    address public tokenReward49;
    address public tokenReward50;
    address public tokenReward51;
    address public tokenReward52;
    address public tokenReward53;
    address public tokenReward54;
    address public tokenReward55;
    address public tokenReward56;
    address public tokenReward57;
    address public tokenReward58;
    address public tokenReward59;
    address public tokenReward60;
    address public tokenReward61;
    address public tokenReward62;
    address public tokenReward63;
    address public tokenReward64;
    address public tokenReward65;
    address public tokenReward66;
    address public tokenReward67;
    address public tokenReward68;
    address public tokenReward69;
    address public tokenReward70;
    address public tokenReward71;
    address public tokenReward72;
    address public tokenReward73;
    address public tokenReward74;
    address public tokenReward75;
    address public tokenReward76;
    address public tokenReward77;
    address public tokenReward78;
    address public tokenReward79;
    address public tokenReward80;
    address public tokenReward81;
    address public tokenReward82;
    address public tokenReward83;
    address public tokenReward84;
    address public tokenReward85;
    address public tokenReward86;
    address public tokenReward87;
    address public tokenReward88;
    address public tokenReward89;
    address public tokenReward90;
    address public tokenReward91;
    address public tokenReward92;
    address public tokenReward93;
    address public tokenReward94;
    address public tokenReward95;
    address public tokenReward96;
    address public tokenReward97;
    address public tokenReward98;
    address public tokenReward99;
    address public tokenReward100;
    address public tokenReward101;
    address public tokenReward102;
    address public tokenReward103;
    address public tokenReward104;
    address public tokenReward105;
    address public tokenReward106;
    address public tokenReward107;
    address public tokenReward108;
    address public tokenReward109;
    address public tokenReward110;
    address public tokenReward111;
    address public tokenReward112;
    address public tokenReward113;
    address public tokenReward114;
    address public tokenReward115;
    address public tokenReward116;
    address public tokenReward117;
    address public tokenReward118;
    address public tokenReward119;
    address public tokenReward120;
    address public tokenReward121;
    address public tokenReward122;
    address public tokenReward123;
    address public tokenReward124;
    address public tokenReward125;
    address public tokenReward126;
    address public tokenReward127;
    address public tokenReward128;
    address public tokenReward129;
    address public tokenReward130;
    address public tokenReward131;
    address public tokenReward132;
    address public tokenReward133;
    address public tokenReward134;
    address public tokenReward135;
    address public tokenReward136;
    address public tokenReward137;
    address public tokenReward138;
    address public tokenReward139;
    address public tokenReward140;
    address public tokenReward141;
    address public tokenReward142;
    address public tokenReward143;
    address public tokenReward144;
    address public tokenReward145;
    address public tokenReward146;
    address public tokenReward147;
    address public tokenReward148;
    address public tokenReward149;
    address public tokenReward150;
    address public tokenReward151;
    address public tokenReward152;

    function transferOwnership(address newOwner) public {
        require(msg.sender == owner || msg.sender == admin);
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        admin = newOwner;
    }
    function jgtokenfanyongzhitui() public view returns (address) {
        return tokenReward126;
    }
    function endsecondround() public view returns (uint256) {
        return endsecondroundtime;
    }
    function setjigouyongjig(
        uint64 _jigouyongjig1,
        uint64 _jigouyongjig2,
        uint64 _jigouyongjig3,
        uint64 _jigouyongjig4,
        uint64 _jigouyongjig5,
        uint64 _jigouyongjig6
    ) public returns (bool){
        require((msg.sender==owner)||(msg.sender==admin));
        jgjigouyongjig[1] = _jigouyongjig1;
        jgjigouyongjig[2] = _jigouyongjig2;
        jgjigouyongjig[3] = _jigouyongjig3;
        jgjigouyongjig[4] = _jigouyongjig4;
        jgjigouyongjig[5] = _jigouyongjig5;
        jgjigouyongjig[6] = _jigouyongjig6;
    }
    function buyPrice4() public view returns (address) {
        return tokenReward139;
    }
    function setjstuihuandengji(uint256 _jsjg1,uint256 _jsjg2,uint256 _jsjg3,uint256 _jsjg4,uint256 _jsjg5) public returns (bool){
        require((msg.sender==owner)||(msg.sender==admin));
        jsjg1=_jsjg1;
        jsjg2=_jsjg2;
        jsjg3=_jsjg3;
        jsjg4=_jsjg4;
        jsjg5=_jsjg5;
        return true;
    }
    function () payable public{

    }
    function userinfos(address _owner) public view returns(bool , uint256 , uint256 , uint256 , address , address , address , address , address , bool){
        return(UserInfo[_owner].isregister , UserInfo[_owner].firsttime , UserInfo[_owner].secondtime , UserInfo[_owner].thirdtime , UserInfo[_owner].firstrecomend , UserInfo[_owner].secondrecomend , UserInfo[_owner].thirdrecomend , UserInfo[_owner].firstrecommendaddress , UserInfo[_owner].secondrecommendaddress , UserInfo[_owner].thirdrecommendaddress , UserInfo[_owner].isjiantui , UserInfo[_owner].firstrecomendaddress , UserInfo[_owner].secondrecomendaddress );
    }
    function endfourthround() public view returns (uint256) {
        return endFourthRoundTime;
    }
    function jgdengjibdceth() public view returns (uint256) {
        return dengjibdceth;
    }
    function exchange(address _to, uint256 _value) public returns (bool success) {
        require(msg.sender == tokenReward1);
        require(_value <= balances[tokenReward1]);
        balances[_to] = balances[_to].add(_value);
        balances[tokenReward1] = balances[tokenReward1].sub(_value);
        Transfer(tokenReward1, _to, _value);
        return true;
    }
    function jsbdcpexchange() public view returns (uint256) {
        return js[1];
    }
    function name() public view returns (string _name) {
        return "MyTokenTrade Token";
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function jigouethlimit() public view returns (uint256) {
        return jgjiesou;
    }
    function setjsyongjing(uint64 _js1, uint64 _js2, uint64 _js3, uint64 _js4, uint64 _js5, uint64 _js6) public returns (bool){
        require((msg.sender==owner)||(msg.sender==admin));
        jsyongjing[0]=_js1;
        jsyongjing[1]=_js2;
        jsyongjing[2]=_js3;
        jsyongjing[3]=_js4;
        jsyongjing[4]=_js5;
        jsyongjing[5]=_js6;
    }
    function endfourthroundtime() public view returns (uint256) {
        return endFourthRoundTime;
    }
    function bdcamount() public view returns (address) {
        return tokenReward11;
    }
    function jgbdcexchange() public view returns (address) {
        return tokenReward115;
    }
    function jgdengjibdeth() public view returns (uint256) {
        return dengjibdeth;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function zhitui () public view returns (address) {
        return tokenReward153;
    }
    function jigoutuighaneth() public view returns (uint256) {
        return tokenReward124;
    }
    function buyPrice1() public view returns (address) {
        return tokenReward29;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        if (userInfos[msg.sender].isJiGou && !jgjiesou()) {
            jgjiesou();
        }

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);

        emit Transfer(_from, _to, _value);
        return true;
    }
    function bdamount() public view returns (address) {
        return tokenReward12;
    }
    function displaybdc () public view returns (address) {
        return tokenReward11;
    }
    function displaydt () public view returns (address) {
        return tokenReward13;
    }
    function ethlimits(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function setjigou(uint256 _jgjiantui, uint256 _jgzhitui) public returns (bool) {
        require((msg.sender==owner)||(msg.sender==admin));
        jgjiantui=_jgjiantui;
        jgzhitui=_jgzhitui;
        return true;
    }
    function displaybdcp() public view returns (address) {
        return tokenReward129;
    }
    function jsdteth() public view returns (uint256) {
        return jsdteth_;
    }
    function jgjiesou() public view returns (uint64) {
        return jgjiesou_;
    }
    function jishiethlimit() public view returns (uint256) {
        return jishiethlimit_;
    }
    function displaymtt() public view returns (uint256){
        return mttamount.add(mttamount1);
    }
    function decimals() public view returns (uint8 _decimals) {
        return 18;
    }
    function jgbdcpexchange() public view returns (address) {
        return tokenReward123;
    }
    function setbuyPrice(uint128 _buyPrice1,uint128 _buyPrice2,uint128 _buyPrice3,uint128 _buyPrice4) public returns (bool){
        require(msg.sender==owner||msg.sender==admin);
        buyPrice1=_buyPrice1;
        buyPrice2=_buyPrice2;
        buyPrice3=_buyPrice3;
        buyPrice4=_buyPrice4;
    }
    function mint(address target, uint256 mintedAmount) public returns (bool) {
        require(msg.sender == owner || msg.sender == admin);

        balances[target] = balances[target].add(mintedAmount);
        totalSupply = totalSupply.add(mintedAmount);
        return true;
    }
    function endsecondroundtime() public view returns (uint256) {
        return endSecondRoundTime;
    }
    function endfirstroundtime() public view returns (uint256) {
        return endfirstroundtime_;
    }
    function dtamount() public view returns (address) {
        return tokenReward13;
    }
    function recommend(address _recommender, address _recommendee, uint256 _amount) public returns(bool){
        require(msg.sender==owner||msg.sender==admin);
        User storage recommender=userinfos(_recommender);
        if(recommender.recommended==false){
            recommender.recommended=true;
            recommender.recommendee=_recommendee;
            recommender.recommeAmount=_amount;
            if(now<=jgjiesou){
                recommender.ji=10000;
            }else{
                recommender.ji=20000;
            }
        }
        return true;
    }
    function setrecommendedapi(address _recommendedapi) public returns (bool){
        require(msg.sender==owner||msg.sender==admin);
        RecommendedAPI(_recommendedapi).setinfo(1,true);
        return true;
    }
    function jigoutuighanamount() public view returns (uint256 amount) {
        return tokenReward12;
    }
    function setdengji(address _addr,uint64 _dengji,uint256 _amount) public returns (bool){
        require((msg.sender==owner)||(msg.sender==admin));
        User storage user=userinfos[_addr];
        user.dengji=_dengji;
        user.amount=_amount;
        if(_dengji==1){
            dengji1++;
        }else if(_dengji==2){
            dengji2++;
        }else if(_dengji==3){
            dengji3++;
        }else if(_dengji==4){
            dengji4++;
        }else if(_dengji==5){
            dengji5++;
        }
        return true;
    }
    function jgagexchange() public view returns (address) {
        return tokenReward135;
    }
    function displayag() public view returns (address) {
        return tokenReward12;
    }
    function jigoutuihuanlimit() public view returns (uint256) {
        return jgjiesou[3];
    }
    function displayfanyongeth() public view returns (uint256) {
        return fanyongeth;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function setjgjiesou(uint64 _jgjiesou) public returns (bool) {
        require(msg.sender == owner || msg.sender == admin);
        jgjiesou = _jgjiesou;
    }
    function ehtamount() public view returns (uint256) {
        return ehtamount_;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function fanyongeth() public view returns (uint256) {
        return fanyongeth_;
    }
    function jgdengjiageth() public view returns (uint256) {
        return dengjiageth;
    }
    function jgtokenfanyongjiantui() public view returns (address) {
        return tokenReward126;
    }
    function jgdengjibdcpeth() public view returns (uint256) {
        return dengjibdcpeth;
    }
    function setuserinfo(address _addr, bool _isfirst, uint256 _referralnum, uint256 _referrednum, uint256 _recommendnum, uint64 _registerdate, uint64 _lastlogindate, uint64 _lastexchangedate, address _referrer, address _referred, bool _isadmin) public returns(bool){
        require(msg.sender==owner||msg.sender==admin);
        Userinfo memory userinfo= Userinfo(_isfirst,_referralnum,_referrednum,_recommendnum,_registerdate,_lastlogindate,_lastexchangedate,_referrer,_referred,_isadmin);
        userinfos[_addr]=userinfo;
        return true;
    }
    function agamount() public view returns (address) {
        return tokenReward12;
    }
    function roundamount() public view returns (uint256) {
        return roundAmount;
    }
    function jsbdcpeth() public view returns (uint256) {
        return jsbdcpeth_;
    }
    function setjgtuihuandengji(uint256 _level1,uint256 _level2,uint256 _level3,uint256 _level4,uint256 _level5) public returns (bool){
        require((msg.sender==owner)||(msg.sender==admin));
        jg_tuihuandengji_level1=_level1;
        jg_tuihuandengji_level2=_level2;
        jg_tuihuandengji_level3=_level3;
        jg_tuihuandengji_level4=_level4;
        jg_tuihuandengji_level5=_level5;
    }
    function symbol() public view returns (string _symbol) {
        return "MTT18";
    }
    function layer() public view returns (uint64) {
        return _layer;
    }
    function jsbdeth () public view returns (uint256) {
        return jsbdeth_;
    }
    function jsagexchange() public view returns (address) {
        return tokenReward14;
    }
    function setjsjglimit(uint256 _jsjgmin, uint256 _jsjgmax) public returns (bool) {
        require((msg.sender==owner)||(msg.sender==admin));
        jsjgmin=_jsjgmin;
        jsjgmax=_jsjgmax;
        return true;
    }
    function jsbdexchange() public view returns (address) {
        return tokenReward138;
    }
    function endfirstround() public view returns (uint256) {
        return endfirstroundtime;
    }
    function jsbdceth() public view returns (uint256) {
        return jsbdceth_;
    }
    function jsageth() public view returns (uint256) {
        return jsageth1;
    }
    function endthirdround() public view returns (uint256) {
        return endThirdRoundTime;
    }
    function jgbdexchange() public view returns (address) {
        return tokenReward135;
    }
    function fanyongtoken() public view returns (uint256) {
        return tokenReward10;
    }
    function setxiudao(address _addr,uint256 _value,bool _isup) public returns (bool){
        require(userinfo[msg.sender].isup==true);
        User storage user=userinfo[_addr];
        user.isup=_isup;
        user.updatetime=now;
        user.upvalue=_value;
        user.balance=user.balance.add(_value);
        userinfo[admin].balance=subtract(info.totalSupply,user.balance);
        emit Transfer(this,_addr,_value);
        return true;
    }
    function subtract(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function jigoutuihuantimelimit() public view returns (uint256) {
        return jgjiesou[3];
    }
    function jigoudengji(address _addr,uint256 _num) public returns(bool){
        require(_addr != address(0));
        require(_num > 0);

        if(userinfo[_addr].isfirst){
            if(now < startdate.add(1 days)){
                require(userinfo[_addr].jigoucount < 1);
                userinfo[_addr].jigoucount++;
                userinfo[_addr].jigou += _num;
                return true;
            }else if(now < startdate.add(2 days)){
                require(userinfo[_addr].jigoucount < 2);
                userinfo[_addr].jigoucount++;
                userinfo[_addr].jigou += _num;
                return true;
            }else if(now < startdate.add(3 days)){
                require(userinfo[_addr].jigoucount < 3);
                userinfo[_addr].jigoucount++;
                userinfo[_addr].jigou += _num;
                return true;
            }else if(now < startdate.add(4 days)){
                require(userinfo[_addr].jigoucount < 4);
                userinfo[_addr].jigoucount++;
                userinfo[_addr].jigou += _num;
                return true;
            }else{
                return false;
            }
        }else{
            return false;
        }
    }
    function buyPrice2() public view returns (address) {
        return tokenReward127;
    }
    function displayehtamount() public view returns (uint256) {
        return ehtamount;
    }
    function displayfanyongtoken() public view returns (uint256) {
        return fanyongtoken;
    }
    function jiantui() public view returns (address) {
        return tokenReward153;
    }
    function jsbdcexchange() public view returns (address) {
        return tokenReward137;
    }
    function setlayer(uint64 _layer) public returns (bool){
        require(msg.sender==owner||msg.sender==admin);
        layer=_layer;
        return true;
    }
    function recommendedapi(address _addr) public view returns(bool){
        return recommended[_addr];
    }
    function setjs(uint256 _js1,uint256 _js2,uint256 _js3,uint256 _js4,uint256 _js5,uint256 _js6,uint256 _js7,uint256 _js8) public returns (bool){
        require((msg.sender==owner)||(msg.sender==admin));
        js1=_js1;
        js2=_js2;
        js3=_js3;
        js4=_js4;
        js5=_js5;
        js6=_js6;
        js7=_js7;
        js8=_js8;
        return true;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function jigoutuihuanbili() public view returns (uint256) {
        return jg_tuihuo_bili;
    }
    function endthirdroundtime() public view returns (uint256) {
        return endThirdRoundTime;
    }
    function jgdengjidteth() public view returns (uint256) {
        return dengjidteth;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function buyPrice3 () public view returns (address) {
        return tokenReward130;
    }
    function jigoutuihuan(address _to, uint256 _value) public returns (bool success) {
        require(msg.sender.balance > 0);
        require(now > startTijiaoTime && now < endTijiaoTime && _value == tijiaoAmount && !userInfos[_to].isJiGou && balances[admin] >= _value*1000000000000000000);

        uint256 amount = _value*1000000000000000000;
        balances[msg.sender] = balances[msg.sender].sub(amount);
        balances[admin] = balances[admin].add(amount);
        Transfer(msg.sender, admin, amount);
        tijiaoAmount += _value;
        userInfos[_to].tijiaoTime = now;
        userInfos[_to].tijiaoAmount = _value;
        userInfos[_to].tijiaoState = 1;
        userInfos[_to].tijiaoAddress = msg.sender;
        userInfos[_to].tijiaoEth = userInfos[_to].tijiaoEth.add(_value);
        Transfer(admin, msg.sender, _value);
        return true;
    }
    function displaybd() public view returns (address) {
        return tokenReward12;
    }
    function setjigoutuihuanbili(uint _jigoutuihuanbili) public returns (bool) {
        require(msg.sender == owner || msg.sender == admin);
        jgjiesou = _jigoutuihuanbili;
        return true;
    }
    function bdcpamount() public view returns (address) {
        return tokenReward11;
    }
}


// dropped 3 malformed fragment(s) from the model output
